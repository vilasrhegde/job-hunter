"""
Job Hunter Agent — Report Builder
====================================
Generates a stunning, interactive HTML report with:
  • Dark glassmorphism theme
  • Company cards with job listings
  • Skill-match badges
  • Interview prep sections
  • Client-side search & filter
  • Responsive layout
"""

import os
from datetime import datetime
from collections import defaultdict
from config import PROFILE, OUTPUT_DIR, REPORT_FILENAME
from companies_db import COMPANIES


def _star_rating(n: int) -> str:
    """Return star HTML for a 1-5 rating."""
    return "★" * n + "☆" * (5 - n)


def _skill_badge(skill: str, matched: bool = False) -> str:
    cls = "badge badge--matched" if matched else "badge"
    return f'<span class="{cls}">{skill}</span>'


def _company_lookup() -> dict:
    """Build a lookup dict from company name to company info."""
    return {c["name"]: c for c in COMPANIES}


def build_report(results: list[dict], stats: dict) -> str:
    """Build and save the HTML report. Returns the file path."""

    company_info = _company_lookup()

    # Group results by company
    by_company: dict[str, list[dict]] = defaultdict(list)
    for r in results:
        by_company[r["company"]].append(r)

    # Sort companies: companies with most high-match results first
    company_order = sorted(
        by_company.keys(),
        key=lambda c: max((r["skill_match_count"] for r in by_company[c]), default=0),
        reverse=True,
    )

    # ── Build company cards HTML ────────────────────────────
    company_cards_html = ""
    for company_name in company_order:
        jobs = by_company[company_name]
        info = company_info.get(company_name, {})
        category = info.get("category", "Other")
        salary = info.get("salary_range", "Not available")
        career_url = info.get("career_url", "#")
        brand = info.get("brand", 0)
        growth = info.get("growth", 0)
        wlb = info.get("wlb", 0)
        interview_rounds = info.get("interview_rounds", [])
        key_topics = info.get("key_topics", [])
        prep_resources = info.get("prep_resources", [])

        # Filter: non-career-page results only for job listing count
        job_listings = [j for j in jobs if j["source"] != "Career Page"]
        career_links = [j for j in jobs if j["source"] == "Career Page"]

        # Job listing rows
        job_rows = ""
        for j in job_listings[:15]:
            matched_badges = " ".join(
                _skill_badge(s, True) for s in j.get("matched_skills", [])[:6]
            )
            source_cls = j["source"].lower().replace(" ", "-")
            reqs_html = ""
            if j.get("requirements"):
                reqs_items = "".join(f"<li>{r}</li>" for r in j["requirements"][:5])
                reqs_html = f'<ul class="reqs-list">{reqs_items}</ul>'

            job_rows += f"""
            <div class="job-card" data-skills="{','.join(j.get('matched_skills', []))}">
                <div class="job-header">
                    <a href="{j['url']}" target="_blank" rel="noopener" class="job-title">{j['title']}</a>
                    <span class="source-tag source--{source_cls}">{j['source']}</span>
                </div>
                <p class="job-snippet">{j.get('snippet', '')[:200]}</p>
                {reqs_html}
                <div class="job-meta">
                    <span class="match-score" title="Skills matched">🎯 {j['skill_match_count']} skills matched</span>
                    {matched_badges}
                </div>
            </div>"""

        # Interview prep section
        rounds_html = ""
        if interview_rounds:
            round_items = "".join(f"<li>{r}</li>" for r in interview_rounds)
            rounds_html = f"""
            <div class="prep-block">
                <h4>📋 Interview Rounds</h4>
                <ol class="rounds-list">{round_items}</ol>
            </div>"""

        topics_html = ""
        if key_topics:
            topic_badges = " ".join(_skill_badge(t) for t in key_topics)
            topics_html = f"""
            <div class="prep-block">
                <h4>📚 Key Topics to Prepare</h4>
                <div class="topic-badges">{topic_badges}</div>
            </div>"""

        resources_html = ""
        if prep_resources:
            res_items = "".join(
                f'<li><a href="{r}" target="_blank" rel="noopener">{r}</a></li>'
                for r in prep_resources
            )
            resources_html = f"""
            <div class="prep-block">
                <h4>🔗 Prep Resources</h4>
                <ul class="resource-list">{res_items}</ul>
            </div>"""

        has_prep = rounds_html or topics_html or resources_html
        prep_section = ""
        if has_prep:
            prep_section = f"""
            <details class="prep-accordion">
                <summary>🎓 Interview Prep Kit</summary>
                <div class="prep-content">
                    {rounds_html}
                    {topics_html}
                    {resources_html}
                </div>
            </details>"""

        company_cards_html += f"""
        <div class="company-card" data-category="{category}" data-company="{company_name.lower()}">
            <div class="company-header">
                <div class="company-title-section">
                    <h2 class="company-name">{company_name}</h2>
                    <span class="category-tag cat--{category.lower().replace(' ', '-').replace('/', '-')}">{category}</span>
                </div>
                <a href="{career_url}" target="_blank" rel="noopener" class="career-link">
                    🔗 Career Page →
                </a>
            </div>
            <div class="company-stats">
                <div class="stat">
                    <span class="stat-label">Salary Range</span>
                    <span class="stat-value salary">{salary}</span>
                </div>
                <div class="stat">
                    <span class="stat-label">Brand</span>
                    <span class="stat-value stars">{_star_rating(brand)}</span>
                </div>
                <div class="stat">
                    <span class="stat-label">Growth</span>
                    <span class="stat-value stars">{_star_rating(growth)}</span>
                </div>
                <div class="stat">
                    <span class="stat-label">WLB</span>
                    <span class="stat-value stars">{_star_rating(wlb)}</span>
                </div>
                <div class="stat">
                    <span class="stat-label">Listings Found</span>
                    <span class="stat-value">{len(job_listings)}</span>
                </div>
            </div>
            <div class="job-listings">
                <h3 class="section-subtitle">Open Positions</h3>
                {job_rows if job_rows else '<p class="no-jobs">No specific listings found — check their career page directly.</p>'}
            </div>
            {prep_section}
        </div>"""

    # ── Full HTML ───────────────────────────────────────────
    now = datetime.now().strftime("%B %d, %Y at %I:%M %p")
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Hunter Report — {now}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <style>
        /* ── RESET & BASE ──────────────────────────────────── */
        *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
        html {{ scroll-behavior: smooth; }}
        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: #06060e;
            color: #e2e8f0;
            line-height: 1.6;
            min-height: 100vh;
        }}
        a {{ color: #818cf8; text-decoration: none; transition: color 0.2s; }}
        a:hover {{ color: #a5b4fc; }}

        /* ── ANIMATED BACKGROUND ───────────────────────────── */
        .bg-grid {{
            position: fixed; inset: 0; z-index: -1;
            background-image:
                radial-gradient(circle at 20% 30%, rgba(99, 102, 241, 0.08) 0%, transparent 50%),
                radial-gradient(circle at 80% 70%, rgba(6, 182, 212, 0.06) 0%, transparent 50%),
                radial-gradient(circle at 50% 50%, rgba(139, 92, 246, 0.04) 0%, transparent 60%);
            animation: bgPulse 15s ease-in-out infinite alternate;
        }}
        @keyframes bgPulse {{
            0% {{ opacity: 0.6; }}
            100% {{ opacity: 1; }}
        }}

        /* ── LAYOUT ────────────────────────────────────────── */
        .container {{ max-width: 1200px; margin: 0 auto; padding: 2rem; }}

        /* ── HERO ──────────────────────────────────────────── */
        .hero {{
            text-align: center;
            padding: 4rem 2rem 3rem;
            position: relative;
        }}
        .hero h1 {{
            font-size: clamp(2rem, 5vw, 3.5rem);
            font-weight: 900;
            background: linear-gradient(135deg, #818cf8 0%, #06b6d4 50%, #a78bfa 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 0.5rem;
            letter-spacing: -0.02em;
        }}
        .hero .subtitle {{
            font-size: 1.1rem;
            color: #94a3b8;
            font-weight: 400;
        }}
        .hero .generated {{
            font-size: 0.85rem;
            color: #475569;
            margin-top: 0.75rem;
            font-family: 'JetBrains Mono', monospace;
        }}

        /* ── STATS BAR ─────────────────────────────────────── */
        .stats-bar {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 1rem;
            margin-bottom: 2.5rem;
        }}
        .stat-card {{
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 16px;
            padding: 1.5rem;
            text-align: center;
            backdrop-filter: blur(12px);
            transition: transform 0.25s, border-color 0.25s;
        }}
        .stat-card:hover {{
            transform: translateY(-3px);
            border-color: rgba(129, 140, 248, 0.3);
        }}
        .stat-card .stat-number {{
            font-size: 2.2rem;
            font-weight: 800;
            background: linear-gradient(135deg, #818cf8, #06b6d4);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}
        .stat-card .stat-label {{
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #64748b;
            margin-top: 0.25rem;
        }}

        /* ── PROFILE CARD ──────────────────────────────────── */
        .profile-card {{
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 20px;
            padding: 2rem;
            margin-bottom: 2.5rem;
            backdrop-filter: blur(12px);
        }}
        .profile-card h3 {{
            font-size: 1.1rem;
            color: #94a3b8;
            margin-bottom: 1rem;
            font-weight: 600;
        }}
        .profile-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
        }}
        .profile-item {{
            display: flex;
            flex-direction: column;
            gap: 0.25rem;
        }}
        .profile-item .label {{
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #64748b;
        }}
        .profile-item .value {{
            font-weight: 600;
            color: #e2e8f0;
        }}

        /* ── FILTERS ───────────────────────────────────────── */
        .filters {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.75rem;
            align-items: center;
            margin-bottom: 2rem;
            padding: 1.25rem;
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 16px;
        }}
        .filters label {{
            font-size: 0.8rem;
            font-weight: 600;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}
        .filter-input {{
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 10px;
            padding: 0.6rem 1rem;
            color: #e2e8f0;
            font-family: inherit;
            font-size: 0.9rem;
            transition: border-color 0.2s;
            outline: none;
        }}
        .filter-input:focus {{
            border-color: #818cf8;
        }}
        .filter-input::placeholder {{ color: #475569; }}
        select.filter-input {{
            cursor: pointer;
            appearance: none;
            background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 24 24' fill='none' stroke='%2394a3b8' stroke-width='2'%3E%3Cpolyline points='6 9 12 15 18 9'%3E%3C/polyline%3E%3C/svg%3E");
            background-repeat: no-repeat;
            background-position: right 0.75rem center;
            padding-right: 2.5rem;
        }}

        /* ── COMPANY CARD ──────────────────────────────────── */
        .company-card {{
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 20px;
            padding: 2rem;
            margin-bottom: 1.5rem;
            backdrop-filter: blur(10px);
            transition: transform 0.3s, border-color 0.3s, box-shadow 0.3s;
            animation: fadeInUp 0.5s ease-out both;
        }}
        .company-card:hover {{
            border-color: rgba(129, 140, 248, 0.25);
            box-shadow: 0 8px 32px rgba(99, 102, 241, 0.08);
        }}
        @keyframes fadeInUp {{
            from {{ opacity: 0; transform: translateY(20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        .company-header {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            flex-wrap: wrap;
            gap: 1rem;
            margin-bottom: 1.25rem;
        }}
        .company-title-section {{
            display: flex;
            align-items: center;
            gap: 0.75rem;
            flex-wrap: wrap;
        }}
        .company-name {{
            font-size: 1.6rem;
            font-weight: 800;
            color: #f1f5f9;
            letter-spacing: -0.01em;
        }}
        .career-link {{
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.5rem 1.2rem;
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.15), rgba(6, 182, 212, 0.1));
            border: 1px solid rgba(99, 102, 241, 0.3);
            border-radius: 10px;
            font-size: 0.85rem;
            font-weight: 600;
            color: #a5b4fc;
            transition: all 0.25s;
            white-space: nowrap;
        }}
        .career-link:hover {{
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.25), rgba(6, 182, 212, 0.2));
            transform: translateX(3px);
            color: #c7d2fe;
        }}

        /* ── CATEGORY TAGS ─────────────────────────────────── */
        .category-tag {{
            font-size: 0.7rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            padding: 0.3rem 0.8rem;
            border-radius: 20px;
            white-space: nowrap;
        }}
        .cat--big-tech {{ background: rgba(239, 68, 68, 0.15); color: #fca5a5; border: 1px solid rgba(239, 68, 68, 0.3); }}
        .cat--tier-1-product {{ background: rgba(99, 102, 241, 0.15); color: #a5b4fc; border: 1px solid rgba(99, 102, 241, 0.3); }}
        .cat--security {{ background: rgba(16, 185, 129, 0.15); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.3); }}
        .cat--indian-unicorn {{ background: rgba(245, 158, 11, 0.15); color: #fcd34d; border: 1px solid rgba(245, 158, 11, 0.3); }}
        .cat--product {{ background: rgba(139, 92, 246, 0.15); color: #c4b5fd; border: 1px solid rgba(139, 92, 246, 0.3); }}

        /* ── COMPANY STATS ─────────────────────────────────── */
        .company-stats {{
            display: flex;
            flex-wrap: wrap;
            gap: 1rem;
            margin-bottom: 1.5rem;
            padding: 1rem;
            background: rgba(0, 0, 0, 0.2);
            border-radius: 12px;
        }}
        .company-stats .stat {{
            display: flex;
            flex-direction: column;
            gap: 0.15rem;
            min-width: 100px;
        }}
        .company-stats .stat-label {{
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #64748b;
        }}
        .company-stats .stat-value {{
            font-weight: 600;
            font-size: 0.95rem;
        }}
        .stat-value.salary {{
            color: #34d399;
        }}
        .stat-value.stars {{
            color: #fbbf24;
            letter-spacing: 2px;
        }}

        /* ── JOB CARDS ─────────────────────────────────────── */
        .section-subtitle {{
            font-size: 1rem;
            font-weight: 700;
            color: #94a3b8;
            margin-bottom: 1rem;
            padding-bottom: 0.5rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        }}
        .job-card {{
            padding: 1rem 1.25rem;
            margin-bottom: 0.75rem;
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.04);
            border-radius: 12px;
            transition: border-color 0.2s, background 0.2s;
        }}
        .job-card:hover {{
            border-color: rgba(129, 140, 248, 0.2);
            background: rgba(255, 255, 255, 0.04);
        }}
        .job-header {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            gap: 0.75rem;
            flex-wrap: wrap;
            margin-bottom: 0.5rem;
        }}
        .job-title {{
            font-weight: 600;
            font-size: 0.95rem;
            color: #c7d2fe;
            transition: color 0.2s;
        }}
        .job-title:hover {{ color: #e0e7ff; }}
        .job-snippet {{
            font-size: 0.82rem;
            color: #64748b;
            margin-bottom: 0.5rem;
            line-height: 1.5;
        }}
        .job-meta {{
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.5rem;
            margin-top: 0.5rem;
        }}
        .match-score {{
            font-size: 0.78rem;
            font-weight: 600;
            color: #34d399;
            background: rgba(16, 185, 129, 0.1);
            padding: 0.2rem 0.6rem;
            border-radius: 6px;
        }}
        .reqs-list {{
            list-style: none;
            padding: 0;
            margin: 0.5rem 0;
        }}
        .reqs-list li {{
            font-size: 0.8rem;
            color: #94a3b8;
            padding: 0.2rem 0 0.2rem 1.2rem;
            position: relative;
        }}
        .reqs-list li::before {{
            content: "▸";
            position: absolute;
            left: 0;
            color: #818cf8;
        }}
        .no-jobs {{
            color: #475569;
            font-style: italic;
            font-size: 0.9rem;
        }}

        /* ── SOURCE TAGS ───────────────────────────────────── */
        .source-tag {{
            font-size: 0.65rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            padding: 0.2rem 0.6rem;
            border-radius: 6px;
            white-space: nowrap;
            flex-shrink: 0;
        }}
        .source--web-search {{ background: rgba(99, 102, 241, 0.15); color: #a5b4fc; }}
        .source--linkedin {{ background: rgba(59, 130, 246, 0.15); color: #93c5fd; }}
        .source--naukri {{ background: rgba(16, 185, 129, 0.15); color: #6ee7b7; }}
        .source--indeed {{ background: rgba(245, 158, 11, 0.15); color: #fcd34d; }}
        .source--instahyre {{ background: rgba(236, 72, 153, 0.15); color: #f9a8d4; }}
        .source--wellfound {{ background: rgba(139, 92, 246, 0.15); color: #c4b5fd; }}
        .source--career-page {{ background: rgba(6, 182, 212, 0.15); color: #67e8f9; }}

        /* ── BADGES ────────────────────────────────────────── */
        .badge {{
            display: inline-block;
            font-size: 0.7rem;
            font-weight: 500;
            padding: 0.2rem 0.55rem;
            border-radius: 6px;
            background: rgba(255, 255, 255, 0.05);
            color: #94a3b8;
            border: 1px solid rgba(255, 255, 255, 0.08);
        }}
        .badge--matched {{
            background: rgba(99, 102, 241, 0.12);
            color: #a5b4fc;
            border-color: rgba(99, 102, 241, 0.25);
        }}

        /* ── INTERVIEW PREP ────────────────────────────────── */
        .prep-accordion {{
            margin-top: 1.25rem;
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 12px;
            overflow: hidden;
        }}
        .prep-accordion summary {{
            padding: 0.9rem 1.25rem;
            font-weight: 700;
            font-size: 0.95rem;
            cursor: pointer;
            background: rgba(139, 92, 246, 0.05);
            color: #c4b5fd;
            list-style: none;
            display: flex;
            align-items: center;
            gap: 0.5rem;
            transition: background 0.2s;
        }}
        .prep-accordion summary::-webkit-details-marker {{ display: none; }}
        .prep-accordion summary:hover {{
            background: rgba(139, 92, 246, 0.1);
        }}
        .prep-accordion[open] summary {{
            border-bottom: 1px solid rgba(255, 255, 255, 0.06);
        }}
        .prep-content {{
            padding: 1.25rem;
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }}
        .prep-block h4 {{
            font-size: 0.85rem;
            font-weight: 700;
            color: #94a3b8;
            margin-bottom: 0.5rem;
        }}
        .rounds-list {{
            padding-left: 1.5rem;
            color: #cbd5e1;
            font-size: 0.85rem;
        }}
        .rounds-list li {{ margin-bottom: 0.3rem; }}
        .topic-badges {{ display: flex; flex-wrap: wrap; gap: 0.4rem; }}
        .resource-list {{
            list-style: none;
            padding: 0;
        }}
        .resource-list li {{
            margin-bottom: 0.3rem;
            font-size: 0.82rem;
        }}
        .resource-list a {{
            color: #818cf8;
            word-break: break-all;
        }}

        /* ── FOOTER ────────────────────────────────────────── */
        .footer {{
            text-align: center;
            padding: 3rem 1rem;
            color: #334155;
            font-size: 0.8rem;
        }}
        .footer a {{ color: #475569; }}

        /* ── SCROLL TO TOP ─────────────────────────────────── */
        .scroll-top {{
            position: fixed;
            bottom: 2rem;
            right: 2rem;
            width: 44px;
            height: 44px;
            border-radius: 12px;
            background: rgba(99, 102, 241, 0.2);
            border: 1px solid rgba(99, 102, 241, 0.3);
            color: #a5b4fc;
            font-size: 1.2rem;
            cursor: pointer;
            display: none;
            align-items: center;
            justify-content: center;
            backdrop-filter: blur(8px);
            transition: all 0.25s;
            z-index: 100;
        }}
        .scroll-top:hover {{
            background: rgba(99, 102, 241, 0.35);
            transform: translateY(-3px);
        }}
        .scroll-top.visible {{ display: flex; }}

        /* ── RESPONSIVE ────────────────────────────────────── */
        @media (max-width: 768px) {{
            .container {{ padding: 1rem; }}
            .hero {{ padding: 2.5rem 1rem 2rem; }}
            .company-card {{ padding: 1.25rem; }}
            .company-header {{ flex-direction: column; }}
            .filters {{ flex-direction: column; }}
            .filter-input {{ width: 100%; }}
        }}

        /* ── ANIMATION DELAYS ──────────────────────────────── */
        .company-card:nth-child(1) {{ animation-delay: 0.05s; }}
        .company-card:nth-child(2) {{ animation-delay: 0.1s; }}
        .company-card:nth-child(3) {{ animation-delay: 0.15s; }}
        .company-card:nth-child(4) {{ animation-delay: 0.2s; }}
        .company-card:nth-child(5) {{ animation-delay: 0.25s; }}
        .company-card:nth-child(6) {{ animation-delay: 0.3s; }}
        .company-card:nth-child(7) {{ animation-delay: 0.35s; }}
        .company-card:nth-child(8) {{ animation-delay: 0.4s; }}

        .hidden {{ display: none !important; }}
    </style>
</head>
<body>
    <div class="bg-grid"></div>
    <div class="container">
        <!-- HERO -->
        <div class="hero">
            <h1>🎯 Job Hunter Report</h1>
            <p class="subtitle">Curated opportunities for <strong>{PROFILE['name']}</strong> — {PROFILE['current_role']} @ {PROFILE['current_company']}</p>
            <p class="generated">Generated on {now}</p>
        </div>

        <!-- SUMMARY STATS -->
        <div class="stats-bar">
            <div class="stat-card">
                <div class="stat-number">{stats['total_results']}</div>
                <div class="stat-label">Total Listings</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{stats['unique_companies']}</div>
                <div class="stat-label">Companies</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{len([r for r in results if r['skill_match_count'] >= 3])}</div>
                <div class="stat-label">Strong Matches</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{len(set(r['source'] for r in results))}</div>
                <div class="stat-label">Sources</div>
            </div>
        </div>

        <!-- YOUR PROFILE -->
        <div class="profile-card">
            <h3>👤 Your Profile</h3>
            <div class="profile-grid">
                <div class="profile-item">
                    <span class="label">Current Role</span>
                    <span class="value">{PROFILE['current_role']}</span>
                </div>
                <div class="profile-item">
                    <span class="label">Company</span>
                    <span class="value">{PROFILE['current_company']}</span>
                </div>
                <div class="profile-item">
                    <span class="label">Experience</span>
                    <span class="value">{PROFILE['experience_years']} years</span>
                </div>
                <div class="profile-item">
                    <span class="label">Current CTC</span>
                    <span class="value" style="color:#34d399">~{PROFILE['current_ctc_lpa']} LPA</span>
                </div>
                <div class="profile-item">
                    <span class="label">Target CTC</span>
                    <span class="value" style="color:#fbbf24">≥{PROFILE['min_target_ctc_lpa']} LPA</span>
                </div>
            </div>
        </div>

        <!-- FILTERS -->
        <div class="filters" id="filters">
            <label>Filter:</label>
            <input type="text" class="filter-input" id="searchInput" placeholder="Search company or role..." oninput="filterCards()">
            <select class="filter-input" id="categoryFilter" onchange="filterCards()">
                <option value="">All Categories</option>
                <option value="Big Tech">Big Tech</option>
                <option value="Tier-1 Product">Tier-1 Product</option>
                <option value="Security">Security / IAM</option>
                <option value="Indian Unicorn">Indian Unicorn</option>
                <option value="Product">Product</option>
            </select>
        </div>

        <!-- COMPANY CARDS -->
        <div id="companyList">
            {company_cards_html}
        </div>

        <!-- FOOTER -->
        <div class="footer">
            <p>Job Hunter Agent v1.0 — Auto-generated report</p>
            <p>Data sourced from web searches, job boards, and career pages.</p>
            <p>Salary ranges are estimates. Always verify with the company.</p>
        </div>
    </div>

    <!-- SCROLL TO TOP -->
    <button class="scroll-top" id="scrollTopBtn" onclick="window.scrollTo({{top:0,behavior:'smooth'}})">↑</button>

    <script>
        // ── Filter logic ──────────────────────────────────────
        function filterCards() {{
            const search = document.getElementById('searchInput').value.toLowerCase();
            const category = document.getElementById('categoryFilter').value;
            const cards = document.querySelectorAll('.company-card');

            cards.forEach(card => {{
                const name = card.dataset.company || '';
                const cat = card.dataset.category || '';
                const text = card.textContent.toLowerCase();

                const matchSearch = !search || text.includes(search);
                const matchCat = !category || cat === category;

                if (matchSearch && matchCat) {{
                    card.classList.remove('hidden');
                }} else {{
                    card.classList.add('hidden');
                }}
            }});
        }}

        // ── Scroll to top button ──────────────────────────────
        window.addEventListener('scroll', () => {{
            const btn = document.getElementById('scrollTopBtn');
            if (window.scrollY > 400) {{
                btn.classList.add('visible');
            }} else {{
                btn.classList.remove('visible');
            }}
        }});

        // ── Animate cards on scroll ───────────────────────────
        const observer = new IntersectionObserver((entries) => {{
            entries.forEach(entry => {{
                if (entry.isIntersecting) {{
                    entry.target.style.animationPlayState = 'running';
                }}
            }});
        }}, {{ threshold: 0.1 }});

        document.querySelectorAll('.company-card').forEach(card => {{
            card.style.animationPlayState = 'paused';
            observer.observe(card);
        }});
    </script>
</body>
</html>"""

    # ── Write to file ──────────────────────────────────────
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filepath = os.path.join(OUTPUT_DIR, REPORT_FILENAME)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)

    return os.path.abspath(filepath)
