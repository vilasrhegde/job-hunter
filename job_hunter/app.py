import os
import sys
import json
import logging
import webbrowser
from typing import List, Dict, Any
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

# Ensure utf-8 output encoding for Windows terminal
if sys.stdout and hasattr(sys.stdout, 'reconfigure') and sys.stdout.encoding != 'utf-8':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except: pass

from config import PROFILE, SEARCH_CONFIG
from companies_db import COMPANIES
from job_searcher import JobSearcher
from report_builder import build_report

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logger = logging.getLogger("job_hunter.api")

os.makedirs("static", exist_ok=True)
os.makedirs("output", exist_ok=True)

class CompanyCreate(BaseModel):
    name: str
    category: str
    career_url: str
    salary_range: str
    search_keywords: str

class ActiveCompaniesUpdate(BaseModel):
    names: list[str]

class ProfileUpdate(BaseModel):
    all_skills_flat: str
    min_target_ctc_lpa: int
    experience_years: int

@app.get("/api/state")
def get_state():
    return {
        "profile": PROFILE,
        "companies": COMPANIES,
        "categories": sorted(list(set(c["category"] for c in COMPANIES)))
    }

@app.post("/api/company")
def add_company(comp: CompanyCreate):
    new_comp = comp.dict()
    new_comp["active"] = True
    new_comp["search_keywords"] = [k.strip() for k in comp.search_keywords.split(",") if k.strip()]
    COMPANIES.append(new_comp)
    try:
        with open("companies_db.py", "a", encoding="utf-8") as f:
            f.write(f"\nCOMPANIES.append({repr(new_comp)})\n")
    except Exception as e:
        pass
    return {"status": "success"}

@app.post("/api/companies/active")
def set_active_companies(update: ActiveCompaniesUpdate):
    for c in COMPANIES:
        c["active"] = c["name"] in update.names
    return {"status": "success"}

@app.post("/api/profile")
def update_profile(profile: ProfileUpdate):
    skills = [s.strip() for s in profile.all_skills_flat.split(",") if s.strip()]
    PROFILE["all_skills_flat"] = skills
    PROFILE["min_target_ctc_lpa"] = profile.min_target_ctc_lpa
    PROFILE["experience_years"] = profile.experience_years
    try:
        with open("config.py", "a", encoding="utf-8") as f:
            f.write(f"\nPROFILE['all_skills_flat'] = {repr(skills)}\n")
            f.write(f"PROFILE['min_target_ctc_lpa'] = {profile.min_target_ctc_lpa}\n")
            f.write(f"PROFILE['experience_years'] = {profile.experience_years}\n")
    except Exception as e:
        pass
    return {"status": "success"}

@app.get("/api/search_stream")
async def search_stream(request: Request):
    async def event_generator():
        yield f"data: {json.dumps({'status': 'started'})}\n\n"
        
        active_targets = [c for c in COMPANIES if c.get("active", True)]
        if not active_targets:
            yield f"data: {json.dumps({'status': 'error', 'message': 'No companies'})}\n\n"
            return
            
        searcher = JobSearcher()
        targets = active_targets
        total = len(targets)
        current = 0
        
        import concurrent.futures
        with concurrent.futures.ThreadPoolExecutor(max_workers=15) as executor:
            futures = {executor.submit(searcher.search_company, comp): comp for comp in targets}
            for future in concurrent.futures.as_completed(futures):
                company = futures[future]
                current += 1
                yield f'data: {json.dumps({"status": "progress", "company": company["name"], "current": current, "total": total})}\n\n'
                try:
                    results = future.result()
                    with searcher.lock:
                        searcher.results.extend(results)
                    yield f'data: {json.dumps({"status": "company_done", "company": company["name"], "found": len(results)})}\n\n'
                except Exception as e:
                    logger.error(f"Error searching {company['name']}: {e}")
                
        yield f'data: {json.dumps({"status": "enriching"})}\n\n'
        
        with searcher.lock:
            searcher.results.sort(key=lambda r: r["skill_match_count"], reverse=True)
            
        searcher.enrich_top_results(top_n=30)
        
        # SORT JOBS TO SHOW HIGHEST MATCH FIRST AND DROP EXPERIENCE REJECTS
        with searcher.lock:
            searcher.results = [r for r in searcher.results if r["skill_match_count"] >= 0]
            searcher.results.sort(key=lambda r: r["found_at"], reverse=True) # Sort to surface most recently processed
            searcher.results.sort(key=lambda r: r["skill_match_count"], reverse=True)
            
        stats = searcher.get_stats()
        report_path = build_report(searcher.results, stats)
        
        final_data = {
            "status": "complete",
            "stats": stats,
            "results": searcher.results[:30], # limit payload size
            "report_url": "/output/job_report.html"
        }
        yield f'data: {json.dumps(final_data)}\n\n'

    return StreamingResponse(event_generator(), media_type="text/event-stream")

@app.get("/", response_class=HTMLResponse)
def read_root():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

app.mount("/output", StaticFiles(directory="output"), name="output")

if __name__ == "__main__":
    url = "http://127.0.0.1:8000"
    print(f"Starting minimal web interface at {url}")
    webbrowser.open(url)
    uvicorn.run(app, host="127.0.0.1", port=8000)
