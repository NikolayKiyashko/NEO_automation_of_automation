#!/usr/bin/env python3
"""
NEO Framework - Crawler Models
Pydantic models for crawler API
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime


class CrawlRequest(BaseModel):
    """Request model for starting a crawl"""

    start_url: Optional[str] = Field(None, description="Starting URL for crawling")
    max_pages: int = Field(default=50, description="Maximum pages to crawl")
    delay_range: tuple = Field(
        default=(1, 3), description="Delay range between requests (min, max) seconds"
    )
    follow_external: bool = Field(default=False, description="Follow external links")
    stealth_mode: bool = Field(default=True, description="Enable stealth mode")
    pages: Optional[List[str]] = Field(
        default=None, description="Specific pages to crawl"
    )
    extract_forms: bool = Field(default=True, description="Extract forms from pages")
    extract_links: bool = Field(default=True, description="Extract links from pages")
    extract_elements: bool = Field(
        default=True, description="Extract interactive elements"
    )


class CrawlResponse(BaseModel):
    """Response model for crawl start"""

    crawl_id: str = Field(..., description="Unique crawl job ID")
    status: str = Field(..., description="Crawl status")
    message: str = Field(..., description="Status message")


class CrawlStatus(BaseModel):
    """Status model for crawl job"""

    crawl_id: str = Field(..., description="Crawl job ID")
    status: str = Field(..., description="Current status")
    start_time: str = Field(..., description="Start time")
    end_time: Optional[str] = Field(None, description="End time")
    progress: int = Field(0, description="Progress percentage")
    pages_crawled: int = Field(0, description="Pages crawled so far")
    total_pages: int = Field(0, description="Total pages to crawl")
    error: Optional[str] = Field(None, description="Error message if failed")


class PageData(BaseModel):
    """Data extracted from a single page"""

    url: str = Field(..., description="Page URL")
    title: Optional[str] = Field(None, description="Page title")
    forms: List[Dict[str, Any]] = Field(default=[], description="Forms found on page")
    links: List[str] = Field(default=[], description="Links found on page")
    elements: List[Dict[str, Any]] = Field(
        default=[], description="Interactive elements"
    )
    status_code: int = Field(..., description="HTTP status code")
    load_time: float = Field(..., description="Page load time in seconds")
    error: Optional[str] = Field(None, description="Error if page failed to load")


class CrawlResults(BaseModel):
    """Complete crawl results"""

    crawl_id: str = Field(..., description="Crawl job ID")
    status: str = Field(..., description="Final status")
    start_time: str = Field(..., description="Start time")
    end_time: str = Field(..., description="End time")
    total_pages: int = Field(..., description="Total pages crawled")
    total_forms: int = Field(..., description="Total forms found")
    total_links: int = Field(..., description="Total links found")
    pages: List[PageData] = Field(..., description="Page data")
    sitemap: Dict[str, List[str]] = Field(default={}, description="Site structure")
    statistics: Dict[str, Any] = Field(default={}, description="Crawl statistics")
