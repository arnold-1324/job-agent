# minimal mock FastAPI for testing tools
from fastapi import FastAPI, Body
from pydantic import BaseModel
from typing import Any, Dict

app = FastAPI()

@app.post("/api/jobs/search")
async def search_jobs(payload: Dict[str, Any] = Body(...)):
    # echo + sample jobs
    return {
        "query": payload,
        "jobs": [
            {
                "jobId": "job-123",
                "title": payload.get("role", "SDE II"),
                "company": "AcmeTech",
                "location": payload.get("location", "Bangalore"),
                "postedAt": "2025-08-11T12:34:00+05:30",
                "url": "https://acmetech.example/jobs/123",
                "usesATS": True,
                "salary": 2200000
            }
        ]
    }

@app.post("/api/resume/parse")
async def parse_resume(payload: Dict[str, Any] = Body(...)):
    return { "parsedResume": { "name":"Arnold Aron", "email":"arnold@example.com", "experience":[{"company":"X","role":"SDE","from":"2023","to":"2024","bullets":["Built APIs"]}] } }

@app.post("/api/resume/tailor")
async def tailor_resume(payload: Dict[str, Any] = Body(...)):
    return {"edited_resume": "Edited resume text...", "edits": ["moved bullet 1", "added keyword: microservices"]}

@app.post("/api/apply/playwright")
async def playwright_apply(payload: Dict[str, Any] = Body(...)):
    return {"status":"prepared", "snapshot":"http://localhost:8000/snapshots/abc.png"}

@app.post("/api/apply/ats")
async def ats_apply(payload: Dict[str, Any] = Body(...)):
    return {"status":"applied", "application_id":"app-456", "candidate_id":"cand-789"}

@app.post("/api/notion/create")
async def notion_create(payload: Dict[str, Any] = Body(...)):
    return {"notion_page_id":"notion-111"}

@app.post("/api/calendar/create")
async def calendar_create(payload: Dict[str, Any] = Body(...)):
    return {"gcal_event_id":"gcal-222"}
