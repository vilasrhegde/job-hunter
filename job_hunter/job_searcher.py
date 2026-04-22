"""
Job Hunter Agent — Search Engine
==================================
Searches the web for job openings using DuckDuckGo and
direct career-page links.  Results are deduplicated and
skill-matched before being returned.
"""

import re
import time
import hashlib
import logging
import threading
import concurrent.futures
from datetime import datetime
from typing import Optional
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
from ddgs import DDGS

from config import PROFILE, SEARCH_CONFIG
from companies_db import COMPANIES

logger = logging.getLogger("job_hunter.searcher")


# ─── Skill matching ────────────────────────────────────────────
def _skill_match_score(text: str) -> tuple[int, list[str]]:
    """Return (match_count, matched_skills) for a block of text."""
    text_lower = text.lower()
    matched = []
    for skill in PROFILE["all_skills_flat"]:
        if skill.lower() in text_lower:
            matched.append(skill)
    return len(matched), matched


def _role_relevance(title: str) -> bool:
    """Check if a job title is relevant to the target roles."""
    title_lower = title.lower()
    # Direct role match
    for role in PROFILE["target_roles"]:
        if role.lower() in title_lower:
            return True
    # Keyword fallback
    keywords = [
        "senior", "staff", "lead", "architect", "principal",
        "sde", "software", "backend", "platform", "security",
        "infrastructure", "devops", "ml engineer", "genai",
        "engineering manager",
    ]
    return any(kw in title_lower for kw in keywords)


def _dedup_key(url: str) -> str:
    """Create a dedup key from a URL (ignoring query params for some sites)."""
    parsed = urlparse(url)
    # For LinkedIn, use the job ID path
    if "linkedin.com" in parsed.netloc:
        path = parsed.path.rstrip("/")
        return hashlib.md5(path.encode()).hexdigest()
    # For others, use full URL without trailing slashes
    clean = f"{parsed.netloc}{parsed.path}".rstrip("/").lower()
    return hashlib.md5(clean.encode()).hexdigest()


# ─── Web search ────────────────────────────────────────────────
class JobSearcher:
    """Multi-source job search engine."""

    def __init__(self):
        self.ddgs = DDGS()
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/125.0.0.0 Safari/537.36"
            )
        })
        self.seen_keys: set[str] = set()
        self.results: list[dict] = []
        self.lock = threading.Lock()

    # ── DuckDuckGo text search ──────────────────────────────
    def _ddg_search(self, query: str, max_results: int = 8) -> list[dict]:
        """Run a DuckDuckGo text search and return raw results."""
        try:
            results = list(self.ddgs.text(
                query,
                max_results=max_results,
                region="in-en",
            ))
            return results
        except Exception as e:
            logger.warning("DDG search failed for '%s': %s", query, e)
            return []

    # ── Scrape a URL for extra detail ───────────────────────
    def _fetch_snippet(self, url: str) -> Optional[str]:
        """Try to fetch the page and extract readable text (first 2000 chars)."""
        try:
            resp = self.session.get(
                url,
                timeout=SEARCH_CONFIG["request_timeout_seconds"],
                allow_redirects=True,
            )
            if resp.status_code != 200:
                return None
            soup = BeautifulSoup(resp.text, "lxml")
            # Remove nav, footer, script, style
            for tag in soup(["nav", "footer", "script", "style", "header", "aside"]):
                tag.decompose()
            text = soup.get_text(separator=" ", strip=True)
            return text[:3000]
        except Exception:
            return None

    # ── Extract requirements from a snippet ─────────────────
    @staticmethod
    def _extract_requirements(text: str) -> list[str]:
        """Try to pull bullet-point-like requirements from page text."""
        if not text:
            return []
        # Common patterns for requirements
        reqs = []
        lines = text.split("\n")
        capture = False
        for line in lines:
            line = line.strip()
            if any(kw in line.lower() for kw in [
                "requirement", "qualification", "what you'll need",
                "what we're looking for", "must have", "skills",
                "experience", "you should have", "about you",
            ]):
                capture = True
                continue
            if capture and line:
                if len(line) > 15 and len(line) < 300:
                    reqs.append(line)
                if len(reqs) >= 10:
                    break
            if capture and not line:
                if reqs:
                    break
        return reqs

    # ── Build a single result dict ──────────────────────────
    def _make_result(
        self,
        company_name: str,
        title: str,
        url: str,
        source: str,
        snippet: str = "",
        requirements: list[str] | None = None,
        salary_hint: str = "",
    ) -> dict | None:
        """Create a result dict; returns None if duplicate."""
        key = _dedup_key(url)
        with self.lock:
            if key in self.seen_keys:
                return None
            self.seen_keys.add(key)

        full_text = f"{title} {snippet} {' '.join(requirements or [])}"
        score, matched = _skill_match_score(full_text)

        return {
            "company": company_name,
            "title": title,
            "url": url,
            "source": source,
            "snippet": snippet[:500] if snippet else "",
            "requirements": requirements or [],
            "salary_hint": salary_hint,
            "skill_match_count": score,
            "matched_skills": matched,
            "found_at": datetime.now().isoformat(),
        }

    # ── Search for a single company ─────────────────────────
    def search_company(self, company: dict) -> list[dict]:
        """Search for jobs at a specific company. Returns new results."""
        company_results = []
        name = company["name"]
        career_url = company["career_url"]
        max_r = SEARCH_CONFIG["max_results_per_query"]

        logger.info("🔍 Searching: %s", name)

        # 1. General search: company + role keywords
        for kw in company.get("search_keywords", ["software engineer"])[:3]:
            query = f"{name} {kw} hiring India 2025 2026"
            raw = self._ddg_search(query, max_results=max_r)
            for r in raw:
                title = r.get("title", "")
                url = r.get("href", "")
                body = r.get("body", "")
                url_lower = url.lower()
                invalid_kws = ["search=", "q=", "keyword=", "jobs/search", "jobs/results", "login", "signup"]
                if not url or any(kw in url_lower for kw in invalid_kws):
                    continue
                    
                result = self._make_result(
                    company_name=name,
                    title=title,
                    url=url,
                    source="Web Search",
                    snippet=body,
                    salary_hint=company.get("salary_range", ""),
                )
                if result:
                    company_results.append(result)
            time.sleep(SEARCH_CONFIG["search_delay_seconds"])

        # 2. Job board searches
        if SEARCH_CONFIG.get("include_job_boards", True):
            for board in SEARCH_CONFIG["job_boards"][:3]:  # limit to top 3 boards
                board_name = board["name"]
                site = board["site"]
                query = f"site:{site} {name} senior engineer India"
                raw = self._ddg_search(query, max_results=5)
                for r in raw:
                    url = r.get("href", "")
                    title = r.get("title", "")
                    body = r.get("body", "")
                        
                    url_lower = url.lower()
                    invalid_kws = ["search=", "q=", "keyword=", "jobs/search", "jobs/results", "login", "signup"]
                    if not url or any(kw in url_lower for kw in invalid_kws):
                        continue
                        
                    result = self._make_result(
                        company_name=name,
                        title=title,
                        url=url,
                        source=board_name,
                        snippet=body,
                        salary_hint=company.get("salary_range", ""),
                    )
                    if result:
                        company_results.append(result)
                time.sleep(SEARCH_CONFIG["search_delay_seconds"])

        logger.info("   ├─ Found %d results for %s", len(company_results), name)
        return company_results

    # ── Run full search across all companies ────────────────
    def search_all(self, companies: list[dict] | None = None) -> list[dict]:
        """Search across all target companies. Returns all results."""
        targets = companies or COMPANIES
        total = len(targets)

        for idx, company in enumerate(targets, 1):
            logger.info("━━━ [%d/%d] %s ━━━", idx, total, company["name"])
            try:
                results = self.search_company(company)
                self.results.extend(results)
            except Exception as e:
                logger.error("Error searching %s: %s", company["name"], e)

        # Sort by skill match score descending
        self.results.sort(key=lambda r: r["skill_match_count"], reverse=True)
        return self.results

    # ── Scrape detailed requirements for top results ────────
    def enrich_top_results(self, top_n: int = 30):
        """Fetch full page content for top-N results and extract requirements."""
        enrichable = [
            r for r in self.results
            if r["source"] != "Career Page" and not r["requirements"]
        ][:top_n]

        logger.info("🔬 Enriching top %d results with page details...", len(enrichable))
        
        def enrich_single(r):
            snippet = self._fetch_snippet(r["url"])
            if snippet:
                r["requirements"] = self._extract_requirements(snippet)
                score, matched = _skill_match_score(snippet)
                
                # Check experience mismatch
                user_exp = PROFILE.get("experience_years", 3)
                import re
                exp_mentions = re.findall(r'(\d+)\s*(?:\+|-|to)?\s*(?:\d+)?\s*(?:years|yrs)', snippet.lower())
                if exp_mentions:
                    try:
                        req_exps = [int(x) for x in exp_mentions if int(x) < 20] # ignore stray numbers like 2025
                        if req_exps and min(req_exps) > user_exp + 2:
                            score = -999 # drastically drop it so it gets filtered out
                    except: pass

                r["skill_match_count"] = score
                r["matched_skills"] = matched
                
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            executor.map(enrich_single, enrichable)

    # ── Summary stats ───────────────────────────────────────
    def get_stats(self) -> dict:
        """Return summary statistics."""
        companies_found = set(r["company"] for r in self.results)
        sources = {}
        for r in self.results:
            src = r["source"]
            sources[src] = sources.get(src, 0) + 1
        return {
            "total_results": len(self.results),
            "unique_companies": len(companies_found),
            "companies_list": sorted(companies_found),
            "by_source": sources,
            "timestamp": datetime.now().isoformat(),
        }
