"""
NEO Parser Service - Main Application
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import requests
from bs4 import BeautifulSoup
import json
from web_parser import WebParser
from document_parser import DocumentParser
from stealth_web_parser import StealthWebParser
from base_parser import WebParserBase

app = FastAPI(
    title="NEO Parser Service",
    description="Web application and documentation parsing service",
    version="0.1.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize parsers
web_parser = WebParser()
document_parser = DocumentParser()
stealth_parser = StealthWebParser()


class ParseRequest(BaseModel):
    """Parse request model"""

    url: str
    parse_level: str = "medium"  # basic, medium, deep
    include_js: bool = True
    include_css: bool = True
    use_stealth: bool = False  # Использовать стелс-режим
    headless: bool = True  # Headless режим для Selenium
    use_proxy: bool = False  # Использовать прокси


class ParsedData(BaseModel):
    """Parsed data model"""

    url: str
    title: str
    elements: Dict[str, Any]
    api_endpoints: List[Dict[str, Any]]
    metadata: Dict[str, Any]


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "neo-parser"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "NEO Parser Service", "version": "0.1.0", "status": "running"}


@app.post("/parse-web")
async def parse_web(request: ParseRequest):
    """
    Parse web application using advanced parser
    """
    try:
        if request.use_stealth:
            # Используем стелс-парсер
            stealth_parser_instance = StealthWebParser(
                headless=request.headless, use_proxy=request.use_proxy
            )
            result = stealth_parser_instance.parse_with_multiple_methods(
                url=request.url, parse_level=request.parse_level
            )
        else:
            # Используем обычный парсер
            result = web_parser.parse_web_application(
                url=request.url, parse_level=request.parse_level
            )

        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])

        return {"status": "success", "data": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/parse-stealth")
async def parse_stealth(request: ParseRequest):
    """
    Стелс-парсинг с максимальной защитой от детектирования
    Автоматически использует несколько методов обхода защит
    """
    try:
        stealth_parser_instance = StealthWebParser(
            headless=request.headless, use_proxy=request.use_proxy
        )

        result = stealth_parser_instance.parse_with_multiple_methods(
            url=request.url, parse_level=request.parse_level
        )

        return {"status": "success", "data": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/parse-document")
async def parse_document(file_path: str):
    """
    Parse document (PDF, Word, Excel, etc.)
    """
    try:
        # Use document parser
        result = document_parser.parse_document(file_path)

        if result["status"] == "error":
            raise HTTPException(status_code=400, detail=result["error"])

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/parse-api")
async def parse_api(api_url: str, api_type: str = "swagger"):
    """
    Parse API documentation
    """
    try:
        # TODO: Implement API parsing logic
        return {
            "status": "success",
            "message": f"API {api_type} parsed successfully",
            "endpoints": [],
            "schemas": {},
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8001)
