#!/usr/bin/env python3
"""
NEO Framework - Crawler Service
Advanced web crawler with stealth capabilities
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import asyncio
from typing import Dict, List, Optional
import uuid
from datetime import datetime

from crawler import NEOWebCrawler
from models import CrawlRequest, CrawlResponse, CrawlStatus, CrawlResults

app = FastAPI(
    title="NEO Crawler Service",
    description="Advanced web crawler with stealth capabilities for NEO Framework",
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for crawl jobs (in production, use Redis)
crawl_jobs: Dict[str, Dict] = {}


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "neo-crawler",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
    }


@app.post("/crawl-website", response_model=CrawlResponse)
async def start_crawl(request: CrawlRequest, background_tasks: BackgroundTasks):
    """Start crawling a website"""
    crawl_id = str(uuid.uuid4())

    # Initialize crawl job
    crawl_jobs[crawl_id] = {
        "id": crawl_id,
        "status": "starting",
        "start_time": datetime.now().isoformat(),
        "request": request.model_dump(),
        "results": None,
        "error": None,
    }

    # Start crawling in background
    background_tasks.add_task(run_crawl, crawl_id, request)

    return CrawlResponse(
        crawl_id=crawl_id, status="started", message="Crawl job started successfully"
    )


@app.get("/crawl-status/{crawl_id}", response_model=CrawlStatus)
async def get_crawl_status(crawl_id: str):
    """Get status of a crawl job"""
    if crawl_id not in crawl_jobs:
        raise HTTPException(status_code=404, detail="Crawl job not found")

    job = crawl_jobs[crawl_id]
    return CrawlStatus(
        crawl_id=crawl_id,
        status=job["status"],
        start_time=job["start_time"],
        end_time=job.get("end_time"),
        progress=job.get("progress", 0),
        pages_crawled=job.get("pages_crawled", 0),
        total_pages=job.get("total_pages", 0),
        error=job.get("error"),
    )


@app.get("/crawl-results/{crawl_id}", response_model=CrawlResults)
async def get_crawl_results(crawl_id: str):
    """Get results of a completed crawl job"""
    if crawl_id not in crawl_jobs:
        raise HTTPException(status_code=404, detail="Crawl job not found")

    job = crawl_jobs[crawl_id]
    if job["status"] != "completed":
        raise HTTPException(status_code=400, detail="Crawl job not completed yet")

    return job["results"]


@app.post("/crawl-pages", response_model=CrawlResponse)
async def crawl_specific_pages(
    request: CrawlRequest, background_tasks: BackgroundTasks
):
    """Crawl specific pages from a list"""
    crawl_id = str(uuid.uuid4())

    # Initialize crawl job
    crawl_jobs[crawl_id] = {
        "id": crawl_id,
        "status": "starting",
        "start_time": datetime.now().isoformat(),
        "request": request.model_dump(),
        "results": None,
        "error": None,
    }

    # Start crawling specific pages in background
    background_tasks.add_task(run_pages_crawl, crawl_id, request)

    return CrawlResponse(
        crawl_id=crawl_id,
        status="started",
        message="Pages crawl job started successfully",
    )


async def run_crawl(crawl_id: str, request: CrawlRequest):
    """Run the actual crawling process"""
    try:
        crawl_jobs[crawl_id]["status"] = "running"

        # Initialize crawler
        crawler = NEOWebCrawler(
            max_pages=request.max_pages,
            delay_range=request.delay_range,
            follow_external=request.follow_external,
            stealth_mode=request.stealth_mode,
        )

        # Start crawling
        if request.start_url:
            results = await crawler.crawl_website(
                start_url=request.start_url,
                callback=lambda progress, pages: update_progress(
                    crawl_id, progress, pages
                ),
            )
        elif request.pages:
            results = await crawler.crawl_pages(
                urls=request.pages,
                callback=lambda progress, pages: update_progress(
                    crawl_id, progress, pages
                ),
            )
        else:
            raise ValueError("Either start_url or pages must be provided")

        # Update job with results
        crawl_jobs[crawl_id].update(
            {
                "status": "completed",
                "end_time": datetime.now().isoformat(),
                "results": results,
                "progress": 100,
            }
        )

    except Exception as e:
        crawl_jobs[crawl_id].update(
            {
                "status": "failed",
                "end_time": datetime.now().isoformat(),
                "error": str(e),
            }
        )


async def run_pages_crawl(crawl_id: str, request: CrawlRequest):
    """Run crawling for specific pages"""
    try:
        crawl_jobs[crawl_id]["status"] = "running"

        # Initialize crawler
        crawler = NEOWebCrawler(
            max_pages=request.max_pages,
            delay_range=request.delay_range,
            follow_external=request.follow_external,
            stealth_mode=request.stealth_mode,
        )

        # Crawl specific pages
        results = await crawler.crawl_pages(
            urls=request.pages,
            callback=lambda progress, pages: update_progress(crawl_id, progress, pages),
        )

        # Update job with results
        crawl_jobs[crawl_id].update(
            {
                "status": "completed",
                "end_time": datetime.now().isoformat(),
                "results": results,
                "progress": 100,
            }
        )

    except Exception as e:
        crawl_jobs[crawl_id].update(
            {
                "status": "failed",
                "end_time": datetime.now().isoformat(),
                "error": str(e),
            }
        )


def update_progress(crawl_id: str, progress: int, pages_crawled: int):
    """Update crawl progress"""
    if crawl_id in crawl_jobs:
        crawl_jobs[crawl_id]["progress"] = progress
        crawl_jobs[crawl_id]["pages_crawled"] = pages_crawled


@app.get("/crawl-jobs")
async def list_crawl_jobs():
    """List all crawl jobs"""
    return {
        "total_jobs": len(crawl_jobs),
        "jobs": [
            {
                "crawl_id": job["id"],
                "status": job["status"],
                "start_time": job["start_time"],
                "end_time": job.get("end_time"),
                "progress": job.get("progress", 0),
            }
            for job in crawl_jobs.values()
        ],
    }


@app.delete("/crawl-jobs/{crawl_id}")
async def delete_crawl_job(crawl_id: str):
    """Delete a crawl job"""
    if crawl_id not in crawl_jobs:
        raise HTTPException(status_code=404, detail="Crawl job not found")

    del crawl_jobs[crawl_id]
    return {"message": "Crawl job deleted successfully"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8005)
