"""
NEO Unified Crawler-Parser - Integrated Intelligence System

This module provides a unified interface for the crawler-parser system,
combining reconnaissance and data extraction into a single comprehensive
intelligence gathering platform.
"""

import asyncio
import json
import logging
import time
import uuid
from typing import Dict, List, Set, Optional, Any, Tuple, Union
from dataclasses import dataclass, asdict
from enum import Enum
from datetime import datetime
import aiofiles
from pathlib import Path

from fastapi import FastAPI, HTTPException, BackgroundTasks, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
import uvicorn

from crawler_engine import CrawlerEngine, StealthConfig, CrawlResult, CrawlStatus
from enhanced_parser import EnhancedParser, ParseLevel, ParseResult
from data_adapter import DataAdapter

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class JobStatus(Enum):
    """Job execution status"""

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class AnalysisType(Enum):
    """Types of analysis to perform"""

    RECONNAISSANCE_ONLY = "reconnaissance_only"
    PARSING_ONLY = "parsing_only"
    FULL_INTELLIGENCE = "full_intelligence"
    SECURITY_FOCUSED = "security_focused"
    PERFORMANCE_FOCUSED = "performance_focused"


@dataclass
class JobConfig:
    """Configuration for crawler-parser job"""

    analysis_type: AnalysisType
    stealth_config: StealthConfig
    parse_level: ParseLevel
    max_pages: int
    max_depth: int
    include_subdomains: bool
    custom_headers: Dict[str, str]
    proxy_settings: Optional[Dict[str, str]]
    output_format: str  # json, xml, csv
    save_screenshots: bool
    save_html: bool
    save_resources: bool


@dataclass
class IntelligenceReport:
    """Comprehensive intelligence report"""

    job_id: str
    target_url: str
    analysis_type: AnalysisType
    status: JobStatus

    # Crawler results
    crawl_results: Optional[CrawlResult]

    # Parser results
    parse_results: List[ParseResult]

    # Intelligence synthesis
    site_intelligence: Dict[str, Any]
    security_assessment: Dict[str, Any]
    performance_analysis: Dict[str, Any]
    business_logic_insights: Dict[str, Any]

    # Recommendations
    optimization_recommendations: List[str]
    security_recommendations: List[str]
    business_recommendations: List[str]

    # Metadata
    execution_time: float
    total_pages_analyzed: int
    success_rate: float
    confidence_score: float
    timestamp: str

    # File outputs
    report_files: List[str]
    screenshot_files: List[str]
    data_files: List[str]


class JobManager:
    """Manages crawler-parser jobs"""

    def __init__(self):
        self.active_jobs: Dict[str, JobStatus] = {}
        self.job_results: Dict[str, IntelligenceReport] = {}
        self.job_configs: Dict[str, JobConfig] = {}

    def create_job(self, config: JobConfig) -> str:
        """Create a new crawler-parser job"""
        job_id = str(uuid.uuid4())
        self.active_jobs[job_id] = JobStatus.PENDING
        self.job_configs[job_id] = config
        logger.info(f"Created job {job_id} with config: {config.analysis_type}")
        return job_id

    def get_job_status(self, job_id: str) -> Optional[JobStatus]:
        """Get job status"""
        return self.active_jobs.get(job_id)

    def get_job_result(self, job_id: str) -> Optional[IntelligenceReport]:
        """Get job result"""
        return self.job_results.get(job_id)

    def update_job_status(self, job_id: str, status: JobStatus):
        """Update job status"""
        self.active_jobs[job_id] = status
        logger.info(f"Job {job_id} status updated to {status}")

    def save_job_result(self, job_id: str, result: IntelligenceReport):
        """Save job result"""
        self.job_results[job_id] = result
        self.active_jobs[job_id] = JobStatus.COMPLETED
        logger.info(f"Job {job_id} result saved")


class UnifiedCrawlerParser:
    """Unified crawler-parser intelligence system"""

    def __init__(self):
        self.job_manager = JobManager()
        self.output_dir = Path("intelligence_outputs")
        self.output_dir.mkdir(exist_ok=True)

        # Initialize data adapter for core service integration
        self.data_adapter = DataAdapter()

        # Create subdirectories
        (self.output_dir / "reports").mkdir(exist_ok=True)
        (self.output_dir / "screenshots").mkdir(exist_ok=True)
        (self.output_dir / "data").mkdir(exist_ok=True)
        (self.output_dir / "html").mkdir(exist_ok=True)

    async def execute_intelligence_job(
        self, job_id: str, target_url: str
    ) -> IntelligenceReport:
        """
        Execute comprehensive intelligence gathering job

        Args:
            job_id: Unique job identifier
            target_url: Target URL to analyze

        Returns:
            IntelligenceReport with comprehensive analysis
        """
        logger.info(f"Starting intelligence job {job_id} for {target_url}")

        start_time = time.time()
        self.job_manager.update_job_status(job_id, JobStatus.RUNNING)

        try:
            config = self.job_manager.job_configs[job_id]

            # Phase 1: Reconnaissance (Crawler)
            crawl_result = None
            if config.analysis_type in [
                AnalysisType.RECONNAISSANCE_ONLY,
                AnalysisType.FULL_INTELLIGENCE,
                AnalysisType.SECURITY_FOCUSED,
                AnalysisType.PERFORMANCE_FOCUSED,
            ]:
                crawl_result = await self._perform_reconnaissance(target_url, config)

            # Phase 2: Data Extraction (Parser)
            parse_results = []
            if config.analysis_type in [
                AnalysisType.PARSING_ONLY,
                AnalysisType.FULL_INTELLIGENCE,
                AnalysisType.SECURITY_FOCUSED,
                AnalysisType.PERFORMANCE_FOCUSED,
            ]:
                parse_results = await self._perform_data_extraction(
                    target_url, config, crawl_result
                )

            # Phase 3: Intelligence Synthesis
            intelligence_data = await self._synthesize_intelligence(
                crawl_result, parse_results, config
            )

            # Phase 4: Generate Report
            report = await self._generate_intelligence_report(
                job_id,
                target_url,
                config,
                crawl_result,
                parse_results,
                intelligence_data,
                time.time() - start_time,
            )

            # Save report and files
            await self._save_report_files(report)

            # Update job manager
            self.job_manager.save_job_result(job_id, report)

            logger.info(f"Intelligence job {job_id} completed successfully")
            return report

        except Exception as e:
            logger.error(f"Intelligence job {job_id} failed: {str(e)}")
            self.job_manager.update_job_status(job_id, JobStatus.FAILED)

            # Create failed report
            failed_report = IntelligenceReport(
                job_id=job_id,
                target_url=target_url,
                analysis_type=(
                    config.analysis_type
                    if "config" in locals()
                    else AnalysisType.FULL_INTELLIGENCE
                ),
                status=JobStatus.FAILED,
                crawl_results=None,
                parse_results=[],
                site_intelligence={},
                security_assessment={"error": str(e)},
                performance_analysis={},
                business_logic_insights={},
                optimization_recommendations=[],
                security_recommendations=[f"Analysis failed: {str(e)}"],
                business_recommendations=[],
                execution_time=time.time() - start_time,
                total_pages_analyzed=0,
                success_rate=0.0,
                confidence_score=0.0,
                timestamp=datetime.now().isoformat(),
                report_files=[],
                screenshot_files=[],
                data_files=[],
            )

            self.job_manager.save_job_result(job_id, failed_report)
            return failed_report

    async def _perform_reconnaissance(
        self, target_url: str, config: JobConfig
    ) -> CrawlResult:
        """Perform reconnaissance using crawler engine"""
        logger.info(f"Starting reconnaissance for {target_url}")

        crawler = CrawlerEngine(config.stealth_config)
        crawl_result = await crawler.crawl_site(target_url, config.max_pages)

        logger.info(
            f"Reconnaissance completed: {crawl_result.total_pages} pages, {len(crawl_result.discovered_urls)} URLs"
        )
        return crawl_result

    async def _perform_data_extraction(
        self, target_url: str, config: JobConfig, crawl_result: Optional[CrawlResult]
    ) -> List[ParseResult]:
        """Perform data extraction using enhanced parser"""
        logger.info(f"Starting data extraction for {target_url}")

        parser = EnhancedParser(config.parse_level)
        parse_results = []

        # Determine URLs to parse
        urls_to_parse = [target_url]
        if crawl_result and crawl_result.discovered_urls:
            urls_to_parse.extend(list(crawl_result.discovered_urls)[: config.max_pages])

        # Parse each URL
        for url in urls_to_parse[: config.max_pages]:
            try:
                # Initialize browser for parsing
                from selenium import webdriver
                from selenium.webdriver.chrome.options import Options

                options = Options()
                options.add_argument("--headless")
                options.add_argument("--no-sandbox")
                options.add_argument("--disable-dev-shm-usage")

                driver = webdriver.Chrome(options=options)

                try:
                    parse_result = await parser.parse_page(url, driver)
                    parse_results.append(parse_result)

                    # Save HTML if requested
                    if config.save_html:
                        await self._save_page_html(url, driver, job_id)

                    # Save screenshot if requested
                    if config.save_screenshots:
                        await self._save_page_screenshot(url, driver, job_id)

                finally:
                    driver.quit()

            except Exception as e:
                logger.warning(f"Failed to parse {url}: {e}")
                continue

        logger.info(f"Data extraction completed: {len(parse_results)} pages parsed")
        return parse_results

    async def _synthesize_intelligence(
        self,
        crawl_result: Optional[CrawlResult],
        parse_results: List[ParseResult],
        config: JobConfig,
    ) -> Dict[str, Any]:
        """Synthesize intelligence from crawler and parser results"""
        logger.info("Synthesizing intelligence data")

        intelligence = {
            "site_overview": {},
            "technology_analysis": {},
            "security_assessment": {},
            "performance_analysis": {},
            "business_logic_insights": {},
            "user_experience_analysis": {},
            "content_analysis": {},
            "api_analysis": {},
        }

        # Site Overview
        if crawl_result:
            intelligence["site_overview"] = {
                "total_pages": crawl_result.total_pages,
                "discovered_urls": len(crawl_result.discovered_urls),
                "site_structure": crawl_result.site_structure,
                "navigation_patterns": crawl_result.site_structure.get(
                    "navigation_patterns", []
                ),
                "page_types": crawl_result.site_structure.get("page_types", {}),
                "success_rate": crawl_result.success_rate,
            }

        # Technology Analysis
        if crawl_result and crawl_result.technology_stack:
            tech_stack = crawl_result.technology_stack
            intelligence["technology_analysis"] = {
                "framework": tech_stack.framework,
                "cms": tech_stack.cms,
                "javascript_libraries": tech_stack.javascript_libs,
                "css_frameworks": tech_stack.css_frameworks,
                "analytics_tools": tech_stack.analytics,
                "cdn_providers": tech_stack.cdn,
                "confidence_score": 0.8,  # Would be calculated based on detection confidence
            }

        # Security Assessment
        security_issues = []
        security_score = 100  # Start with perfect score

        if crawl_result and crawl_result.security_info:
            security_info = crawl_result.security_info

            # Check for authentication forms
            if not security_info.authentication_forms:
                security_issues.append("No authentication mechanisms detected")
                security_score -= 10

            # Check for CSRF protection
            if not security_info.csrf_tokens:
                security_issues.append("No CSRF protection detected")
                security_score -= 15

            # Check security headers
            missing_headers = []
            required_headers = [
                "X-Frame-Options",
                "X-Content-Type-Options",
                "X-XSS-Protection",
            ]
            for header in required_headers:
                if header not in security_info.security_headers:
                    missing_headers.append(header)
                    security_score -= 5

            if missing_headers:
                security_issues.append(
                    f"Missing security headers: {', '.join(missing_headers)}"
                )

        # Analyze forms for security
        for parse_result in parse_results:
            for form in parse_result.forms:
                if not form.csrf_protection:
                    security_issues.append(f"Form {form.form_id} lacks CSRF protection")
                    security_score -= 5

                if form.form_method == "GET" and form.input_fields:
                    security_issues.append(
                        f"Form {form.form_id} uses GET method for sensitive data"
                    )
                    security_score -= 10

        intelligence["security_assessment"] = {
            "security_score": max(security_score, 0),
            "security_issues": security_issues,
            "authentication_mechanisms": (
                len(crawl_result.security_info.authentication_forms)
                if crawl_result
                else 0
            ),
            "csrf_protection": (
                len(crawl_result.security_info.csrf_tokens) if crawl_result else 0
            ),
            "security_headers": (
                crawl_result.security_info.security_headers if crawl_result else {}
            ),
            "recommendations": self._generate_security_recommendations(security_issues),
        }

        # Performance Analysis
        performance_metrics = {
            "average_page_load_time": 0,
            "total_pages_analyzed": len(parse_results),
            "accessibility_score": 0,
            "performance_issues": [],
        }

        if parse_results:
            total_load_time = sum(
                result.performance_metrics.get("page_load_time", 0)
                for result in parse_results
            )
            performance_metrics["average_page_load_time"] = total_load_time / len(
                parse_results
            )

            total_accessibility = sum(
                result.accessibility_score for result in parse_results
            )
            performance_metrics["accessibility_score"] = total_accessibility / len(
                parse_results
            )

            # Check for performance issues
            if performance_metrics["average_page_load_time"] > 3.0:
                performance_metrics["performance_issues"].append(
                    "Slow page load times detected"
                )

            if performance_metrics["accessibility_score"] < 0.7:
                performance_metrics["performance_issues"].append(
                    "Accessibility issues detected"
                )

        intelligence["performance_analysis"] = performance_metrics

        # Business Logic Insights
        business_insights = {
            "form_analysis": {},
            "user_flows": {},
            "data_handling": {},
            "business_processes": [],
        }

        # Analyze forms for business logic
        total_forms = sum(len(result.forms) for result in parse_results)
        auth_forms = sum(
            len(
                [
                    f
                    for f in result.forms
                    if f.form_action and "login" in f.form_action.lower()
                ]
            )
            for result in parse_results
        )
        data_forms = sum(
            len(
                [
                    f
                    for f in result.forms
                    if any(
                        field.element_type == "input"
                        and field.attributes.get("type")
                        in ["text", "email", "password"]
                        for field in f.input_fields
                    )
                ]
            )
            for result in parse_results
        )

        business_insights["form_analysis"] = {
            "total_forms": total_forms,
            "authentication_forms": auth_forms,
            "data_collection_forms": data_forms,
            "file_upload_forms": sum(
                len([f for f in result.forms if f.file_uploads])
                for result in parse_results
            ),
        }

        # API Analysis
        all_apis = []
        for parse_result in parse_results:
            all_apis.extend(parse_result.api_endpoints)

        intelligence["api_analysis"] = {
            "total_endpoints": len(all_apis),
            "endpoints_by_method": self._categorize_apis_by_method(all_apis),
            "authentication_required": len(
                [api for api in all_apis if api.authentication_required]
            ),
            "rest_endpoints": len([api for api in all_apis if "/api/" in api.url]),
            "ajax_endpoints": len([api for api in all_apis if "/ajax/" in api.url]),
        }

        logger.info("Intelligence synthesis completed")
        return intelligence

    def _generate_security_recommendations(
        self, security_issues: List[str]
    ) -> List[str]:
        """Generate security recommendations based on issues"""
        recommendations = []

        for issue in security_issues:
            if "CSRF protection" in issue:
                recommendations.append("Implement CSRF tokens for all forms")
            elif "security headers" in issue:
                recommendations.append(
                    "Add missing security headers to server configuration"
                )
            elif "authentication" in issue:
                recommendations.append("Implement proper authentication mechanisms")
            elif "GET method" in issue:
                recommendations.append("Use POST method for sensitive form data")

        return recommendations

    def _categorize_apis_by_method(self, apis: List) -> Dict[str, int]:
        """Categorize APIs by HTTP method"""
        methods = {}
        for api in apis:
            method = api.method.upper()
            methods[method] = methods.get(method, 0) + 1
        return methods

    async def _generate_intelligence_report(
        self,
        job_id: str,
        target_url: str,
        config: JobConfig,
        crawl_result: Optional[CrawlResult],
        parse_results: List[ParseResult],
        intelligence_data: Dict[str, Any],
        execution_time: float,
    ) -> IntelligenceReport:
        """Generate comprehensive intelligence report"""

        # Calculate overall metrics
        total_pages = len(parse_results)
        success_rate = len(parse_results) / max(
            len(crawl_result.discovered_urls) if crawl_result else 1, 1
        )

        # Calculate confidence score
        confidence_score = 0.0
        if crawl_result:
            confidence_score += 0.3 * crawl_result.success_rate
        if parse_results:
            avg_parse_confidence = sum(
                result.success_rate for result in parse_results
            ) / len(parse_results)
            confidence_score += 0.4 * avg_parse_confidence
        if (
            intelligence_data.get("security_assessment", {}).get("security_score", 0)
            > 0
        ):
            confidence_score += 0.3 * (
                intelligence_data["security_assessment"]["security_score"] / 100
            )

        # Generate recommendations
        optimization_recommendations = self._generate_optimization_recommendations(
            intelligence_data
        )
        security_recommendations = intelligence_data.get("security_assessment", {}).get(
            "recommendations", []
        )
        business_recommendations = self._generate_business_recommendations(
            intelligence_data
        )

        return IntelligenceReport(
            job_id=job_id,
            target_url=target_url,
            analysis_type=config.analysis_type,
            status=JobStatus.COMPLETED,
            crawl_results=crawl_result,
            parse_results=parse_results,
            site_intelligence=intelligence_data.get("site_overview", {}),
            security_assessment=intelligence_data.get("security_assessment", {}),
            performance_analysis=intelligence_data.get("performance_analysis", {}),
            business_logic_insights=intelligence_data.get(
                "business_logic_insights", {}
            ),
            optimization_recommendations=optimization_recommendations,
            security_recommendations=security_recommendations,
            business_recommendations=business_recommendations,
            execution_time=execution_time,
            total_pages_analyzed=total_pages,
            success_rate=success_rate,
            confidence_score=confidence_score,
            timestamp=datetime.now().isoformat(),
            report_files=[],
            screenshot_files=[],
            data_files=[],
        )

    def _generate_optimization_recommendations(
        self, intelligence_data: Dict[str, Any]
    ) -> List[str]:
        """Generate optimization recommendations"""
        recommendations = []

        # Performance recommendations
        performance = intelligence_data.get("performance_analysis", {})
        if performance.get("average_page_load_time", 0) > 2.0:
            recommendations.append(
                "Optimize page load times - consider image compression and lazy loading"
            )

        if performance.get("accessibility_score", 1) < 0.8:
            recommendations.append(
                "Improve accessibility - add alt text to images and proper heading structure"
            )

        # Technology recommendations
        tech = intelligence_data.get("technology_analysis", {})
        if not tech.get("css_frameworks"):
            recommendations.append(
                "Consider using a CSS framework for consistent styling"
            )

        return recommendations

    def _generate_business_recommendations(
        self, intelligence_data: Dict[str, Any]
    ) -> List[str]:
        """Generate business recommendations"""
        recommendations = []

        # API recommendations
        api_analysis = intelligence_data.get("api_analysis", {})
        if api_analysis.get("total_endpoints", 0) == 0:
            recommendations.append(
                "Consider implementing API endpoints for better data management"
            )

        # Form recommendations
        business_insights = intelligence_data.get("business_logic_insights", {})
        form_analysis = business_insights.get("form_analysis", {})
        if form_analysis.get("total_forms", 0) == 0:
            recommendations.append(
                "Consider adding forms for user interaction and data collection"
            )

        return recommendations

    async def _save_page_html(self, url: str, driver, job_id: str):
        """Save page HTML"""
        try:
            safe_url = (
                url.replace("://", "_")
                .replace("/", "_")
                .replace("?", "_")
                .replace("&", "_")
            )
            filename = f"{job_id}_{safe_url}.html"
            filepath = self.output_dir / "html" / filename

            async with aiofiles.open(filepath, "w", encoding="utf-8") as f:
                await f.write(driver.page_source)

        except Exception as e:
            logger.warning(f"Failed to save HTML for {url}: {e}")

    async def _save_page_screenshot(self, url: str, driver, job_id: str):
        """Save page screenshot"""
        try:
            safe_url = (
                url.replace("://", "_")
                .replace("/", "_")
                .replace("?", "_")
                .replace("&", "_")
            )
            filename = f"{job_id}_{safe_url}.png"
            filepath = self.output_dir / "screenshots" / filename

            driver.save_screenshot(str(filepath))

        except Exception as e:
            logger.warning(f"Failed to save screenshot for {url}: {e}")

    def get_core_service_data(
        self, job_id: str, target_url: str
    ) -> Optional[Dict[str, Any]]:
        """
        Get data in core service compatible format

        Args:
            job_id: Job identifier
            target_url: Target URL

        Returns:
            Core service compatible data structure or None if job not found
        """
        try:
            result = self.job_manager.get_job_result(job_id)
            if not result:
                logger.warning(f"Job result not found for job_id: {job_id}")
                return None

            # Use data adapter to convert to core service format
            core_service_data = self.data_adapter.get_core_service_format(
                result, target_url
            )

            logger.info(
                f"Successfully converted intelligence report to core service format"
            )
            return core_service_data

        except Exception as e:
            logger.error(f"Failed to get core service data: {e}")
            return None

    def load_latest_core_service_data(
        self, target_url: str
    ) -> Optional[Dict[str, Any]]:
        """
        Load latest core service compatible data for a target URL

        Args:
            target_url: Target URL to load data for

        Returns:
            Latest core service compatible data or None if not found
        """
        try:
            return self.data_adapter.load_latest_adapted_data(target_url)
        except Exception as e:
            logger.error(f"Failed to load latest core service data: {e}")
            return None

    async def _save_report_files(self, report: IntelligenceReport):
        """Save report files"""
        try:
            # Save main report as JSON
            report_filename = f"intelligence_report_{report.job_id}.json"
            report_filepath = self.output_dir / "reports" / report_filename

            # Convert dataclass to dict for JSON serialization
            report_dict = asdict(report)

            async with aiofiles.open(report_filepath, "w", encoding="utf-8") as f:
                await f.write(json.dumps(report_dict, indent=2, default=str))

            report.report_files.append(str(report_filepath))

            # Save summary report
            summary_filename = f"summary_{report.job_id}.txt"
            summary_filepath = self.output_dir / "reports" / summary_filename

            summary_content = self._generate_summary_report(report)

            async with aiofiles.open(summary_filepath, "w", encoding="utf-8") as f:
                await f.write(summary_content)

            report.report_files.append(str(summary_filepath))

        except Exception as e:
            logger.warning(f"Failed to save report files: {e}")

    def _generate_summary_report(self, report: IntelligenceReport) -> str:
        """Generate human-readable summary report"""
        summary = f"""
NEO Intelligence Report Summary
==============================

Job ID: {report.job_id}
Target URL: {report.target_url}
Analysis Type: {report.analysis_type.value}
Execution Time: {report.execution_time:.2f} seconds
Timestamp: {report.timestamp}

OVERVIEW
--------
Total Pages Analyzed: {report.total_pages_analyzed}
Success Rate: {report.success_rate:.2%}
Confidence Score: {report.confidence_score:.2%}

SECURITY ASSESSMENT
-------------------
Security Score: {report.security_assessment.get('security_score', 0)}/100
Security Issues: {len(report.security_assessment.get('security_issues', []))}
CSRF Protection: {report.security_assessment.get('csrf_protection', 0)} tokens found
Authentication Forms: {report.security_assessment.get('authentication_mechanisms', 0)} detected

PERFORMANCE ANALYSIS
--------------------
Average Page Load Time: {report.performance_analysis.get('average_page_load_time', 0):.2f} seconds
Accessibility Score: {report.performance_analysis.get('accessibility_score', 0):.2%}
Performance Issues: {len(report.performance_analysis.get('performance_issues', []))}

RECOMMENDATIONS
---------------
Security Recommendations:
{chr(10).join(f"- {rec}" for rec in report.security_recommendations)}

Optimization Recommendations:
{chr(10).join(f"- {rec}" for rec in report.optimization_recommendations)}

Business Recommendations:
{chr(10).join(f"- {rec}" for rec in report.business_recommendations)}

FILES GENERATED
---------------
Report Files: {len(report.report_files)}
Screenshot Files: {len(report.screenshot_files)}
Data Files: {len(report.data_files)}
"""
        return summary


# FastAPI Application
app = FastAPI(
    title="NEO Unified Crawler-Parser",
    description="Advanced web intelligence gathering system combining reconnaissance and data extraction",
    version="2.0.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000", "http://127.0.0.1:3000", "http://127.0.0.1:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global instance
unified_system = UnifiedCrawlerParser()


# Pydantic models for API
class CrawlParseRequest(BaseModel):
    target_url: str = Field(..., description="Target URL to analyze")
    analysis_type: AnalysisType = Field(
        default=AnalysisType.FULL_INTELLIGENCE,
        description="Type of analysis to perform",
    )
    max_pages: int = Field(default=50, description="Maximum number of pages to analyze")
    max_depth: int = Field(default=3, description="Maximum crawling depth")
    parse_level: ParseLevel = Field(
        default=ParseLevel.STANDARD, description="Parsing depth level"
    )
    stealth_mode: bool = Field(default=True, description="Enable stealth mode")
    save_screenshots: bool = Field(default=False, description="Save page screenshots")
    save_html: bool = Field(default=False, description="Save page HTML")
    custom_headers: Dict[str, str] = Field(
        default={}, description="Custom HTTP headers"
    )


class JobStatusResponse(BaseModel):
    job_id: str
    status: JobStatus
    progress: Optional[float] = None
    message: Optional[str] = None


class IntelligenceReportResponse(BaseModel):
    job_id: str
    status: JobStatus
    report: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


# API Endpoints
@app.post("/crawl-and-parse", response_model=JobStatusResponse)
async def start_crawl_parse_job(
    request: CrawlParseRequest, background_tasks: BackgroundTasks
):
    """Start a comprehensive crawl and parse job"""
    try:
        # Create stealth config
        stealth_config = StealthConfig()
        stealth_config.use_stealth = request.stealth_mode
        stealth_config.max_pages = request.max_pages
        stealth_config.max_depth = request.max_depth

        # Create job config
        job_config = JobConfig(
            analysis_type=request.analysis_type,
            stealth_config=stealth_config,
            parse_level=request.parse_level,
            max_pages=request.max_pages,
            max_depth=request.max_depth,
            include_subdomains=False,
            custom_headers=request.custom_headers,
            proxy_settings=None,
            output_format="json",
            save_screenshots=request.save_screenshots,
            save_html=request.save_html,
            save_resources=False,
        )

        # Create job
        job_id = unified_system.job_manager.create_job(job_config)

        # Start background task
        background_tasks.add_task(
            unified_system.execute_intelligence_job, job_id, request.target_url
        )

        return JobStatusResponse(
            job_id=job_id,
            status=JobStatus.PENDING,
            progress=0.0,
            message="Job created and queued for execution",
        )

    except Exception as e:
        logger.error(f"Failed to create job: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/status/{job_id}", response_model=JobStatusResponse)
async def get_job_status(job_id: str):
    """Get job status and progress"""
    try:
        status = unified_system.job_manager.get_job_status(job_id)
        if not status:
            raise HTTPException(status_code=404, detail="Job not found")

        return JobStatusResponse(
            job_id=job_id,
            status=status,
            progress=(
                50.0
                if status == JobStatus.RUNNING
                else 100.0 if status == JobStatus.COMPLETED else 0.0
            ),
            message=f"Job status: {status.value}",
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get job status: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/report/{job_id}", response_model=IntelligenceReportResponse)
async def get_job_report(job_id: str):
    """Get comprehensive intelligence report"""
    try:
        result = unified_system.job_manager.get_job_result(job_id)
        if not result:
            raise HTTPException(status_code=404, detail="Job result not found")

        # Convert dataclass to dict for JSON response
        report_dict = asdict(result)

        return IntelligenceReportResponse(
            job_id=job_id, status=result.status, report=report_dict
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get job report: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "NEO Unified Crawler-Parser",
        "version": "2.0.0",
        "active_jobs": len(unified_system.job_manager.active_jobs),
        "completed_jobs": len(unified_system.job_manager.job_results),
    }


if __name__ == "__main__":
    uvicorn.run(
        "unified_crawler_parser:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info",
    )
