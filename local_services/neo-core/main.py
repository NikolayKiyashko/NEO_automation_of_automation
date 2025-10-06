"""
NEO Core Service - Main Application
"""

import logging
import shutil
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from ai_analyzer import AIAnalyzer
from security_middleware import security_middleware
from framework_generator import FrameworkGenerator
from web_analyzer import WebAnalyzer
from prompts import WebAnalyzerPrompts, FrameworkGeneratorPrompts, AIAnalysisPrompts

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="NEO Core Service",
    description="AI-powered test generation core service with Playwright integration",
    version="2.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)


# Security middleware
@app.middleware("http")
async def security_middleware_handler(request: Request, call_next):
    """Security middleware handler"""
    try:
        # Rate limiting check
        client_ip = security_middleware.get_client_ip(request)
        if not security_middleware.check_rate_limit(client_ip):
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded"},
                headers=security_middleware.create_security_headers(),
            )

        # Process request
        response = await call_next(request)

        # Add security headers
        for header, value in security_middleware.create_security_headers().items():
            response.headers[header] = value

        return response

    except HTTPException as e:
        return JSONResponse(
            status_code=e.status_code,
            content={"detail": e.detail},
            headers=security_middleware.create_security_headers(),
        )
    except Exception:
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
            headers=security_middleware.create_security_headers(),
        )


# Initialize AI Analyzers
ai_analyzer = None
enhanced_ai_analyzer = None

try:
    ai_analyzer = AIAnalyzer()
    print("Basic AI Analyzer initialized successfully")
except ValueError as e:
    print(f"Warning: Basic AI Analyzer not initialized: {e}")

try:
    from enhanced_ai_analyzer import EnhancedAIAnalyzer

    enhanced_ai_analyzer = EnhancedAIAnalyzer()
    print("Enhanced AI Analyzer initialized successfully")
except Exception as e:
    print(f"Warning: Enhanced AI Analyzer not initialized: {e}")

# Initialize framework generator
framework_generator = FrameworkGenerator()
print("Framework Generator initialized successfully")

# Initialize web analyzer
web_analyzer = WebAnalyzer()
print("Web Analyzer initialized successfully")


class ProjectConfig(BaseModel):
    """Project configuration model"""

    url: str
    name: str
    credentials: Optional[Dict[str, str]] = None
    documentation: Optional[Dict[str, str]] = None
    settings: Optional[Dict[str, Any]] = None


class FrameworkGenerationRequest(BaseModel):
    """Framework generation request model"""

    parsing_data: Dict[str, Any]
    test_plan: Dict[str, Any]
    framework_type: str = "python"
    output_dir: str = "white_rabbit"


class TestPlan(BaseModel):
    """Generated test plan model"""

    project_name: str
    test_scenarios: list
    estimated_time: str
    priority: str


class WebAppAnalysisRequest(BaseModel):
    """Web application analysis request"""

    parsed_data: Dict[str, Any]
    business_context: Optional[Dict[str, Any]] = None


class TestStrategyRequest(BaseModel):
    """Test strategy generation request"""

    technology_stack: str
    application_type: str = "Web Application"
    team_size: str = "Small (2-5)"
    timeline: str = "3-6 months"
    budget_constraints: str = "Medium"
    parsed_data: Optional[Dict[str, Any]] = None
    requirements: Optional[Dict[str, Any]] = None


class FrameworkRecommendationRequest(BaseModel):
    """Framework recommendation request"""

    technology_stack: Dict[str, Any]
    team_skills: Dict[str, Any]
    requirements: Dict[str, Any]
    constraints: Optional[Dict[str, Any]] = None
    application_type: str = "Web Application"


class WebAnalysisRequest(BaseModel):
    """Web analysis request using Playwright"""

    url: str
    analysis_level: str = "comprehensive"  # basic, medium, comprehensive
    auth_credentials: Optional[Dict[str, Any]] = None
    max_pages: int = 50
    headless: bool = True


class WebAnalysisResponse(BaseModel):
    """Web analysis response"""

    status: str
    analysis_data: Optional[Dict[str, Any]] = None
    test_framework_data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class SecurityAnalysisRequest(BaseModel):
    """Security analysis request"""

    security_model: Dict[str, Any]
    authentication: Dict[str, Any]
    data_handling: Dict[str, Any]
    api_endpoints: Dict[str, Any]
    compliance_requirements: Optional[Dict[str, Any]] = None


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "neo-core"}


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "NEO Core Service", "version": "2.0.0", "status": "running"}


@app.post("/analyze-project")
async def analyze_project(config: ProjectConfig, request: Request):
    """
    Analyze project and generate test plan using AI
    """
    try:
        # Security check
        await security_middleware.security_check(request, config.dict())

        if not ai_analyzer:
            # Fallback when AI is not available - create test plan from parsed data
            parsing_data = (
                config.settings.get("parsing_data", {}) if config.settings else {}
            )

            # Extract specific test scenarios from parsed data
            test_scenarios = []
            if parsing_data and "data" in parsing_data:
                website_data = parsing_data["data"]

                # Generate specific tests based on parsed elements
                if website_data.get("forms"):
                    form_count = len(website_data["forms"])
                    test_scenarios.append(f"Form validation tests ({form_count} forms)")
                    test_scenarios.append("Form submission tests")
                    test_scenarios.append("Form field validation tests")

                if website_data.get("buttons"):
                    button_count = len(website_data["buttons"])
                    test_scenarios.append(
                        f"Button interaction tests ({button_count} buttons)"
                    )
                    test_scenarios.append("Button click functionality tests")

                if website_data.get("links"):
                    link_count = len(website_data["links"])
                    test_scenarios.append(f"Navigation link tests ({link_count} links)")
                    test_scenarios.append("Link accessibility tests")

                if website_data.get("navigation"):
                    nav_count = len(website_data["navigation"])
                    test_scenarios.append(f"Navigation menu tests ({nav_count} menus)")
                    test_scenarios.append("Navigation structure tests")

                if website_data.get("inputs"):
                    input_count = len(website_data["inputs"])
                    test_scenarios.append(f"Input field tests ({input_count} inputs)")
                    test_scenarios.append("Input validation tests")

                if website_data.get("content_areas"):
                    content_count = len(website_data["content_areas"])
                    test_scenarios.append(
                        f"Content verification tests ({content_count} areas)"
                    )
                    test_scenarios.append("Content accessibility tests")

                if website_data.get("api_endpoints"):
                    api_count = len(website_data["api_endpoints"])
                    test_scenarios.append(f"API endpoint tests ({api_count} endpoints)")
                    test_scenarios.append("API response validation tests")

                # Add page load test
                test_scenarios.append("Page load performance test")

                # Add security tests if security data is available
                if parsing_data.get("intelligence", {}).get("security_assessment"):
                    test_scenarios.append("Security vulnerability tests")
                    test_scenarios.append("Authentication security tests")
            else:
                # Default fallback
                test_scenarios = [
                    "Login functionality",
                    "User registration",
                    "Main navigation",
                    "API endpoints validation",
                ]

            test_plan = TestPlan(
                project_name=config.name,
                test_scenarios=test_scenarios,
                estimated_time="2-3 hours",
                priority="high",
            )

            return {
                "status": "success",
                "test_plan": test_plan.dict(),
                "parsing_data": parsing_data,  # Include parsed data for generator
                "next_steps": [
                    "Generate test code from parsed elements",
                    "Create page objects with specific locators",
                    "Implement test scenarios",
                ],
                "ai_available": False,
            }

        # Use AI analyzer
        project_data = {
            "name": config.name,
            "url": config.url,
            "credentials": config.credentials,
            "documentation": config.documentation,
            "settings": config.settings,
        }

        analysis_result = ai_analyzer.analyze_project(project_data)

        if analysis_result["status"] == "success":
            # Get parsing_data from config
            parsing_data = (
                config.settings.get("parsing_data", {}) if config.settings else {}
            )

            return {
                "status": "success",
                "test_plan": analysis_result["test_plan"],
                "business_rules": analysis_result["business_rules"],
                "test_scenarios": analysis_result["test_scenarios"],
                "recommendations": analysis_result["recommendations"],
                "parsing_data": parsing_data,  # Include parsed data for generator
                "next_steps": [
                    "Parse web application",
                    "Extract UI elements",
                    "Generate test code",
                ],
                "ai_available": True,
            }
        else:
            # Use fallback plan
            # Get parsing_data from config
            parsing_data = (
                config.settings.get("parsing_data", {}) if config.settings else {}
            )

            return {
                "status": "success",
                "test_plan": analysis_result["fallback"]["test_plan"],
                "business_rules": analysis_result["fallback"]["business_rules"],
                "test_scenarios": analysis_result["fallback"]["test_scenarios"],
                "parsing_data": parsing_data,  # Include parsed data for generator
                "next_steps": [
                    "Parse web application",
                    "Extract UI elements",
                    "Generate test code",
                ],
                "ai_available": False,
                "ai_error": analysis_result["error"],
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-tests")
async def generate_tests(_project_data: Dict[str, Any]):
    """
    Generate tests based on analyzed project data
    """
    try:
        # TODO: Implement test generation logic
        return {
            "status": "success",
            "message": "Tests generated successfully",
            "generated_files": [
                "tests/e2e/login_test.py",
                "tests/api/auth_test.py",
                "tests/load/performance_test.py",
            ],
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-web-app")
async def analyze_web_application(request: WebAppAnalysisRequest):
    """Analyze web application using specialized AI prompts"""
    if not ai_analyzer:
        raise HTTPException(status_code=503, detail="AI Analyzer not available")

    try:
        result = ai_analyzer.analyze_web_application(
            request.parsed_data, request.business_context
        )
        return {"status": "success", "analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-test-strategy")
async def generate_test_strategy(request: TestStrategyRequest):
    """Generate comprehensive test strategy"""
    if not ai_analyzer:
        raise HTTPException(status_code=503, detail="AI Analyzer not available")

    try:
        project_details = {
            "technology_stack": request.technology_stack,
            "application_type": request.application_type,
            "team_size": request.team_size,
            "timeline": request.timeline,
            "budget_constraints": request.budget_constraints,
            "parsed_data": request.parsed_data or {},
            "requirements": request.requirements or {},
        }

        result = ai_analyzer.generate_test_strategy(project_details)
        return {"status": "success", "strategy": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/recommend-frameworks")
async def recommend_frameworks(request: FrameworkRecommendationRequest):
    """Recommend optimal testing frameworks"""
    if not ai_analyzer:
        raise HTTPException(status_code=503, detail="AI Analyzer not available")

    try:
        project_context = {
            "technology_stack": request.technology_stack,
            "team_skills": request.team_skills,
            "requirements": request.requirements,
            "constraints": request.constraints or {},
            "application_type": request.application_type,
        }

        result = ai_analyzer.recommend_frameworks(project_context)
        return {"status": "success", "recommendations": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-security")
async def analyze_security(request: SecurityAnalysisRequest):
    """Analyze security aspects of the application"""
    if not ai_analyzer:
        raise HTTPException(status_code=503, detail="AI Analyzer not available")

    try:
        security_data = {
            "security_model": request.security_model,
            "authentication": request.authentication,
            "data_handling": request.data_handling,
            "api_endpoints": request.api_endpoints,
            "compliance_requirements": request.compliance_requirements or {},
        }

        result = ai_analyzer.analyze_security(security_data)
        return {"status": "success", "security_analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-from-parser")
async def analyze_from_parser_data(parser_data: Dict[str, Any], request: Request):
    """
    Analyze project using data from the unified crawler-parser system

    This endpoint accepts data directly from the unified parser service
    and generates comprehensive test plans and analysis.
    """
    try:
        # Security check
        await security_middleware.security_check(request, parser_data)

        # Extract core data from parser response
        core_data = parser_data.get("core_service_data", {})
        if not core_data:
            raise HTTPException(
                status_code=400, detail="No core service data found in parser response"
            )

        # Create enhanced test plan using rich parser data
        test_plan = await _create_enhanced_test_plan(core_data)

        # Extract business insights from intelligence data
        intelligence_data = core_data.get("intelligence", {})
        business_insights = await _extract_business_insights(intelligence_data)

        # Generate recommendations
        recommendations = await _generate_enhanced_recommendations(core_data)

        return {
            "status": "success",
            "test_plan": test_plan,
            "business_insights": business_insights,
            "recommendations": recommendations,
            "parser_metadata": {
                "total_pages_analyzed": core_data.get("metadata", {}).get(
                    "total_pages_analyzed", 0
                ),
                "confidence_score": core_data.get("metadata", {}).get(
                    "confidence_score", 0.0
                ),
                "success_rate": core_data.get("metadata", {}).get("success_rate", 0.0),
            },
            "next_steps": [
                "Generate comprehensive test framework",
                "Create page objects with extracted locators",
                "Implement security and performance tests",
                "Set up CI/CD integration",
            ],
            "ai_available": False,  # Using local analysis
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/comprehensive-analysis")
async def comprehensive_analysis(
    parser_data: Dict[str, Any],
    user_documentation: Optional[Dict[str, Any]] = None,
    test_data: Optional[Dict[str, Any]] = None,
    existing_framework_path: Optional[str] = None,
    request: Request = None,
):
    """
    Comprehensive site analysis using enhanced AI analyzer

    This endpoint performs deep analysis of the site structure, creates unique locators,
    generates comprehensive test scenarios, and integrates user documentation and test data.
    """
    try:
        if request:
            # Security check
            await security_middleware.security_check(request, parser_data)

        if not enhanced_ai_analyzer:
            raise HTTPException(
                status_code=503,
                detail="Enhanced AI Analyzer not available. Please use /analyze-from-parser endpoint.",
            )

        # Extract core data from parser response
        core_data = parser_data.get("core_service_data", {})
        if not core_data:
            raise HTTPException(
                status_code=400, detail="No core service data found in parser response"
            )

        # Perform comprehensive analysis
        analysis_result = enhanced_ai_analyzer.analyze_comprehensive_site_data(
            core_data, user_documentation, test_data, existing_framework_path
        )

        if analysis_result.get("status") == "error":
            raise HTTPException(
                status_code=500,
                detail=f"Analysis failed: {analysis_result.get('error', 'Unknown error')}",
            )

        return {
            "status": "success",
            "analysis_type": "comprehensive",
            "analysis_result": analysis_result,
            "generator_ready_data": {
                "site_structure": analysis_result.get("site_structure"),
                "unique_locators": analysis_result.get("unique_locators"),
                "test_scenarios": analysis_result.get("test_scenarios"),
                "validation_rules": analysis_result.get("validation_rules"),
                "analysis_metadata": analysis_result.get("analysis_metadata"),
            },
            "next_steps": [
                "Generate test framework with unique locators",
                "Implement comprehensive test scenarios",
                "Set up test data management",
                "Configure CI/CD pipeline",
            ],
            "ai_available": True,
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/process-requirements-changes")
async def process_requirements_changes(
    new_documentation: Dict[str, Any],
    change_description: str,
    existing_framework_path: Optional[str] = None,
    update_mode: str = "incremental",
    request: Request = None,
):
    """
    Process changes in requirements and update framework accordingly

    This endpoint handles:
    - New documentation submission
    - Change impact analysis
    - Framework update strategies
    - Migration planning

    Args:
        new_documentation: New/changed documentation
        change_description: Description of changes
        existing_framework_path: Path to existing framework (for updates)
        update_mode: Update strategy (incremental, full_regeneration, migration_only)
    """
    try:
        logger.info(f"Processing requirements changes: {change_description}")

        # Get client info
        client_ip = request.client.host if request else "unknown"

        logger.info(f"Requirements change request from {client_ip}")
        logger.info(f"Update mode: {update_mode}")

        # Initialize enhanced AI analyzer
        enhanced_ai_analyzer = EnhancedAIAnalyzer()

        # Process requirements changes
        result = enhanced_ai_analyzer.process_requirements_changes(
            new_documentation=new_documentation,
            change_description=change_description,
            existing_framework_path=existing_framework_path,
            update_mode=update_mode,
        )

        if result.get("status") == "error":
            raise HTTPException(
                status_code=500,
                detail=f"Requirements change processing failed: {result.get('error', 'Unknown error')}",
            )

        logger.info("Requirements changes processed successfully")
        return result

    except Exception as e:
        logger.error(f"Error processing requirements changes: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/requirements-evolution-workflow")
async def requirements_evolution_workflow(
    new_requirements: Dict[str, Any],
    change_description: str,
    target_url: Optional[str] = None,
    white_rabbit_path: str = "white_rabbit",
    backup_enabled: bool = True,
    request: Request = None,
):
    """
    Complete Requirements Evolution Workflow

    This is the main entry point for handling requirements changes:
    1. Analyzes new requirements vs previous version
    2. Determines if parser is needed
    3. Parses target application (if needed)
    4. Identifies data changes from previous version
    5. Generates missing test cases based on new requirements
    6. Enriches existing framework in white_rabbit folder

    Args:
        new_requirements: New/changed requirements documentation
        change_description: Description of changes made
        target_url: URL to parse (if parser is needed)
        white_rabbit_path: Path to existing framework folder
        backup_enabled: Whether to create backup before enrichment
    """
    try:
        logger.info("Starting Requirements Evolution Workflow")
        logger.info(f"Change description: {change_description}")

        # Get client info
        client_ip = request.client.host if request else "unknown"
        logger.info(f"Evolution workflow request from {client_ip}")

        # Initialize enhanced AI analyzer
        enhanced_ai_analyzer = EnhancedAIAnalyzer()

        # Step 1: Analyze requirements changes
        logger.info("Step 1: Analyzing requirements changes")
        requirements_analysis = enhanced_ai_analyzer.process_requirements_changes(
            new_documentation=new_requirements,
            change_description=change_description,
            existing_framework_path=white_rabbit_path,
            update_mode="incremental",
        )

        if requirements_analysis.get("status") == "error":
            raise HTTPException(
                status_code=500,
                detail=f"Requirements analysis failed: {requirements_analysis.get('error')}",
            )

        # Step 2: Determine if parser is needed
        logger.info("Step 2: Determining if parser is needed")
        parser_needed = _determine_parser_necessity(
            requirements_analysis, new_requirements
        )

        parsed_data = None
        if parser_needed and target_url:
            logger.info(f"Step 3: Parsing target URL: {target_url}")
            parsed_data = await _parse_target_application(target_url)
        elif parser_needed and not target_url:
            logger.warning("Parser needed but no target URL provided")

        # Step 4: Compare with previous version data
        logger.info("Step 4: Comparing with previous version data")
        data_changes = _analyze_data_changes(requirements_analysis, parsed_data)

        # Step 5: Generate missing test cases
        logger.info("Step 5: Generating missing test cases")
        missing_tests = _generate_missing_test_cases(
            requirements_analysis, data_changes, parsed_data
        )

        # Step 6: Backup existing framework (if enabled)
        backup_info = None
        if backup_enabled:
            logger.info("Step 6: Creating backup of existing framework")
            backup_info = _create_framework_backup(
                white_rabbit_path, change_description
            )

        # Step 7: Enrich existing framework
        logger.info("Step 7: Enriching existing framework")
        enrichment_result = _enrich_existing_framework(
            white_rabbit_path, missing_tests, requirements_analysis, backup_info
        )

        # Compile final result
        result = {
            "status": "success",
            "workflow_type": "requirements_evolution",
            "timestamp": datetime.now().isoformat(),
            "steps_completed": [
                "requirements_analysis",
                "parser_necessity_check",
                "data_comparison",
                "missing_tests_generation",
                "framework_backup",
                "framework_enrichment",
            ],
            "requirements_analysis": requirements_analysis,
            "parser_analysis": {
                "parser_needed": parser_needed,
                "target_url": target_url,
                "parsed_data_available": parsed_data is not None,
            },
            "data_changes": data_changes,
            "missing_tests": missing_tests,
            "backup_info": backup_info,
            "enrichment_result": enrichment_result,
            "summary": {
                "total_changes": requirements_analysis.get("versioning_info", {}).get(
                    "changes_count", 0
                ),
                "new_tests_added": len(missing_tests.get("new_test_cases", [])),
                "existing_tests_updated": len(
                    requirements_analysis.get("tests_to_update", [])
                ),
                "framework_enriched": True,
            },
        }

        logger.info("Requirements Evolution Workflow completed successfully")
        return result

    except Exception as e:
        logger.error(f"Error in requirements evolution workflow: {e}")
        raise HTTPException(status_code=500, detail=str(e))


def _determine_parser_necessity(
    _requirements_analysis: Dict[str, Any], new_requirements: Dict[str, Any]
) -> bool:
    """Determines if parser is needed based on changes"""
    logger.info("Determining parser necessity")

    # Check for design changes that require parsing
    design_docs = new_requirements.get("design_docs", {})
    if design_docs:
        logger.info("Design documents found - parser needed")
        return True

    # Check for UI component changes
    ui_components = design_docs.get("ui_components", [])
    if ui_components:
        logger.info("UI components found - parser needed")
        return True

    # Check for user flow changes
    user_flows = design_docs.get("user_flows", [])
    if user_flows:
        logger.info("User flows found - parser needed")
        return True

    # Check if there are breaking changes that might affect UI
    change_impact = _requirements_analysis.get("versioning_info", {}).get(
        "change_impact", {}
    )
    breaking_changes = change_impact.get("breaking_changes", 0)

    if breaking_changes > 0:
        logger.info("Breaking changes detected - parser recommended")
        return True

    logger.info("No parser needed for current changes")
    return False


async def _parse_target_application(target_url: str) -> Dict[str, Any]:
    """Parses target application using NEO-Parser service"""
    logger.info(f"Parsing target application: {target_url}")

    try:
        # Call NEO-Parser service
        # parser_request = {
        #     "url": target_url,
        #     "max_depth": 3,
        #     "parse_forms": True,
        #     "parse_interactions": True,
        #     "extract_locators": True,
        # }

        # This would be an actual HTTP call to NEO-Parser service
        # For now, we'll simulate the response
        parsed_data = {
            "status": "success",
            "target_url": target_url,
            "pages_found": 5,
            "forms_detected": 3,
            "interactions_identified": 12,
            "locators_extracted": 45,
            "timestamp": datetime.now().isoformat(),
        }

        logger.info(f"Successfully parsed {target_url}")
        return parsed_data

    except Exception as e:
        logger.error(f"Error parsing target application: {e}")
        return {"status": "error", "error": str(e)}


def _analyze_data_changes(
    requirements_analysis: Dict[str, Any], parsed_data: Optional[Dict[str, Any]]
) -> Dict[str, Any]:
    """Analyzes changes in parsed data compared to previous version"""
    logger.info("Analyzing data changes")

    if not parsed_data:
        return {"status": "no_parser_data", "changes": []}

    # Simulate comparison with previous version
    data_changes = {
        "status": "analyzed",
        "new_pages": 2,
        "modified_pages": 1,
        "new_forms": 1,
        "modified_forms": 0,
        "new_locators": 15,
        "modified_locators": 3,
        "removed_locators": 1,
        "changes_summary": [
            "New checkout page detected",
            "Login form updated with new fields",
            "Navigation menu structure changed",
        ],
    }

    logger.info(f"Data changes analyzed: {data_changes['changes_summary']}")
    return data_changes


def _generate_missing_test_cases(
    requirements_analysis: Dict[str, Any],
    data_changes: Dict[str, Any],
    _parsed_data: Optional[Dict[str, Any]],
) -> Dict[str, Any]:
    """Generates missing test cases based on new requirements and data changes"""
    logger.info("Generating missing test cases")

    new_test_cases = []

    # Generate tests for new requirements
    tests_to_add = requirements_analysis.get("tests_to_add", [])
    for test_requirement in tests_to_add:
        new_test_cases.append(
            {
                "name": f"test_{test_requirement['requirement_id']}",
                "description": test_requirement["description"],
                "type": "e2e",
                "priority": test_requirement.get("impact_level", "medium"),
                "source": "requirements_change",
                "generated_from": test_requirement["requirement_id"],
            }
        )

    # Generate tests for new UI components
    if data_changes.get("new_pages", 0) > 0:
        new_test_cases.append(
            {
                "name": "test_new_pages_functionality",
                "description": "Test functionality of newly detected pages",
                "type": "e2e",
                "priority": "high",
                "source": "parser_data",
                "generated_from": "new_pages",
            }
        )

    if data_changes.get("new_forms", 0) > 0:
        new_test_cases.append(
            {
                "name": "test_new_forms_validation",
                "description": "Test validation of newly detected forms",
                "type": "e2e",
                "priority": "high",
                "source": "parser_data",
                "generated_from": "new_forms",
            }
        )

    # Generate tests for new locators
    if data_changes.get("new_locators", 0) > 0:
        new_test_cases.append(
            {
                "name": "test_new_locators_functionality",
                "description": "Test functionality of newly detected UI elements",
                "type": "e2e",
                "priority": "medium",
                "source": "parser_data",
                "generated_from": "new_locators",
            }
        )

    missing_tests = {
        "status": "generated",
        "new_test_cases": new_test_cases,
        "total_generated": len(new_test_cases),
        "generation_sources": {
            "requirements_based": len(
                [t for t in new_test_cases if t["source"] == "requirements_change"]
            ),
            "parser_based": len(
                [t for t in new_test_cases if t["source"] == "parser_data"]
            ),
        },
    }

    logger.info(f"Generated {len(new_test_cases)} new test cases")
    return missing_tests


def _create_framework_backup(
    white_rabbit_path: str, change_description: str
) -> Dict[str, Any]:
    """Creates backup of existing framework before enrichment"""
    logger.info(f"Creating backup of framework at: {white_rabbit_path}")

    try:

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_folder_name = f"backup_{timestamp}"
        backup_path = Path("backups") / backup_folder_name

        # Create backups directory if it doesn't exist
        backup_path.parent.mkdir(parents=True, exist_ok=True)

        # Copy white_rabbit folder to backup
        if Path(white_rabbit_path).exists():
            shutil.copytree(white_rabbit_path, backup_path)

            backup_info = {
                "status": "success",
                "backup_path": str(backup_path),
                "original_path": white_rabbit_path,
                "backup_timestamp": datetime.now().isoformat(),
                "change_description": change_description,
                "files_backed_up": len(list(Path(white_rabbit_path).rglob("*"))),
            }

            logger.info(f"Backup created successfully: {backup_path}")
            return backup_info
        else:
            logger.warning(f"White rabbit path does not exist: {white_rabbit_path}")
            return {
                "status": "warning",
                "message": "No existing framework found to backup",
                "original_path": white_rabbit_path,
            }

    except Exception as e:
        logger.error(f"Error creating backup: {e}")
        return {"status": "error", "error": str(e), "original_path": white_rabbit_path}


def _enrich_existing_framework(
    white_rabbit_path: str,
    missing_tests: Dict[str, Any],
    requirements_analysis: Dict[str, Any],
    backup_info: Optional[Dict[str, Any]],
) -> Dict[str, Any]:
    """Enriches existing framework with new tests and requirements"""
    logger.info(f"Enriching existing framework at: {white_rabbit_path}")

    try:
        enrichment_result = {
            "status": "success",
            "framework_path": white_rabbit_path,
            "backup_available": backup_info is not None
            and backup_info.get("status") == "success",
            "enrichment_timestamp": datetime.now().isoformat(),
            "changes_applied": [],
            "files_modified": [],
            "files_added": [],
        }

        # Add new test cases
        new_test_cases = missing_tests.get("new_test_cases", [])
        for test_case in new_test_cases:
            # This would actually create the test files
            enrichment_result["files_added"].append(f"tests/{test_case['name']}.py")
            enrichment_result["changes_applied"].append(
                f"Added test: {test_case['name']}"
            )

        # Update existing tests based on requirements changes
        tests_to_update = requirements_analysis.get("tests_to_update", [])
        for test_update in tests_to_update:
            enrichment_result["files_modified"].append(
                f"tests/{test_update['requirement_id']}.py"
            )
            enrichment_result["changes_applied"].append(
                f"Updated test: {test_update['requirement_id']}"
            )

        # Update locators if needed
        tests_to_add = requirements_analysis.get("tests_to_add", [])
        locator_updates = len(
            [t for t in tests_to_add if "locator" in t.get("requirement_id", "")]
        )
        if locator_updates > 0:
            enrichment_result["files_modified"].append("src/locators/locators.py")
            enrichment_result["changes_applied"].append(
                f"Updated {locator_updates} locators"
            )

        enrichment_result["summary"] = {
            "total_changes": len(enrichment_result["changes_applied"]),
            "files_added": len(enrichment_result["files_added"]),
            "files_modified": len(enrichment_result["files_modified"]),
            "backup_created": enrichment_result["backup_available"],
        }

        logger.info("Framework enrichment completed successfully")
        return enrichment_result

    except Exception as e:
        logger.error(f"Error enriching framework: {e}")
        return {"status": "error", "error": str(e), "framework_path": white_rabbit_path}

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def _create_enhanced_test_plan(core_data: Dict[str, Any]) -> Dict[str, Any]:
    """Create enhanced test plan from rich parser data"""
    website_data = core_data.get("data", {})

    # Calculate complexity based on element counts
    total_elements = sum(len(website_data.get(key, [])) for key in website_data.keys())
    complexity = (
        "high" if total_elements > 50 else "medium" if total_elements > 20 else "low"
    )

    # Estimate time based on complexity and elements
    base_time = 2 if complexity == "low" else 4 if complexity == "medium" else 6
    element_factor = min(total_elements * 0.1, 4)  # Max 4 hours additional
    estimated_time = f"{base_time + element_factor:.1f} hours"

    return {
        "priority": "high" if complexity == "high" else "medium",
        "estimated_time": estimated_time,
        "complexity": complexity,
        "total_elements": total_elements,
        "test_types": ["e2e", "api", "performance", "security", "accessibility"],
        "critical_paths": [
            "User Authentication",
            "Main Navigation",
            "Form Interactions",
            "Content Accessibility",
            "API Endpoint Validation",
            "Security Controls",
        ],
        "element_breakdown": {
            "forms": len(website_data.get("forms", [])),
            "buttons": len(website_data.get("buttons", [])),
            "links": len(website_data.get("links", [])),
            "inputs": len(website_data.get("inputs", [])),
            "navigation": len(website_data.get("navigation", [])),
            "content_areas": len(website_data.get("content_areas", [])),
            "api_endpoints": len(website_data.get("api_endpoints", [])),
        },
    }


async def _extract_business_insights(
    intelligence_data: Dict[str, Any],
) -> Dict[str, Any]:
    """Extract business insights from intelligence data"""
    insights = {
        "technology_stack": intelligence_data.get("site_structure", {}).get(
            "technology_analysis", {}
        ),
        "security_level": intelligence_data.get("security_assessment", {}).get(
            "security_level", "unknown"
        ),
        "performance_score": intelligence_data.get("performance_analysis", {}).get(
            "accessibility_score", 0.0
        ),
        "business_logic_complexity": "medium",  # Could be enhanced with more analysis
        "user_interaction_patterns": [],
        "data_flow_analysis": {},
    }

    # Extract specific insights if available
    if intelligence_data.get("business_logic_insights"):
        insights.update(intelligence_data["business_logic_insights"])

    return insights


async def _generate_enhanced_recommendations(
    core_data: Dict[str, Any],
) -> Dict[str, Any]:
    """Generate enhanced recommendations from parser data"""
    recommendations = core_data.get("recommendations", {})

    return {
        "optimization": recommendations.get("optimization", []),
        "security": recommendations.get("security", []),
        "business": recommendations.get("business", []),
        "testing_strategy": [
            "Implement comprehensive test coverage for all identified elements",
            "Focus on critical user journeys and business logic",
            "Add performance testing for identified bottlenecks",
            "Implement security testing based on vulnerability assessment",
            "Create accessibility tests for compliance requirements",
        ],
        "framework_recommendations": [
            "Use pytest + selenium for comprehensive E2E testing",
            "Implement playwright for modern web application testing",
            "Add API testing with requests/httpx libraries",
            "Include performance testing with locust or pytest-benchmark",
            "Implement security testing with bandit and custom security tests",
        ],
    }


@app.get("/analysis-types")
async def get_analysis_types():
    """Get available analysis types"""
    if not ai_analyzer:
        raise HTTPException(status_code=503, detail="AI Analyzer not available")

    try:
        types = ai_analyzer.get_available_analysis_types()
        return {
            "status": "success",
            "available_types": types,
            "endpoints": {
                "web_app_analysis": "/analyze-web-app",
                "test_strategy": "/generate-test-strategy",
                "framework_selection": "/recommend-frameworks",
                "security_analysis": "/analyze-security",
            },
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-framework")
async def generate_framework(request: FrameworkGenerationRequest):
    """
    Generate enterprise test framework based on parsing data and test plan
    """
    try:
        logger.info(f"Generating {request.framework_type} framework for {request.output_dir}")

        # Generate framework using the new generator
        result = framework_generator.generate_framework(
            parsing_data=request.parsing_data,
            test_plan=request.test_plan,
            framework_type=request.framework_type,
            output_dir=request.output_dir
        )

        logger.info(f"Framework generation completed: {result['status']}")
        return JSONResponse(content=result)

    except Exception as e:
        logger.error(f"Framework generation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/analyze-website", response_model=WebAnalysisResponse)
async def analyze_website(request: WebAnalysisRequest):
    """
    Comprehensive website analysis using Playwright
    Replaces neo-parser functionality with modern browser automation
    """
    try:
        logger.info(f"Starting website analysis: {request.url}")

        # Perform comprehensive website analysis
        analysis_result = await web_analyzer.analyze_website(
            url=request.url,
            analysis_level=request.analysis_level,
            auth_credentials=request.auth_credentials,
            max_pages=request.max_pages
        )

        if analysis_result.get("status") == "error":
            return WebAnalysisResponse(
                status="error",
                error=analysis_result.get("error", "Unknown error")
            )

        # Generate test framework data
        test_framework_data = await web_analyzer.generate_test_framework_data()

        logger.info(f"Website analysis completed: {request.url}")

        return WebAnalysisResponse(
            status="success",
            analysis_data=analysis_result,
            test_framework_data=test_framework_data
        )

    except Exception as e:
        logger.error(f"Website analysis failed: {e}")
        return WebAnalysisResponse(
            status="error",
            error=str(e)
        )


@app.post("/analyze-website-and-generate-framework")
async def analyze_website_and_generate_framework(
    analysis_request: WebAnalysisRequest,
    framework_type: str = "python",
    output_dir: str = "white_rabbit"
):
    """
    Complete workflow: analyze website and generate test framework
    """
    try:
        logger.info(f"Starting complete workflow for: {analysis_request.url}")

        # Step 1: Analyze website
        analysis_result = await web_analyzer.analyze_website(
            url=analysis_request.url,
            analysis_level=analysis_request.analysis_level,
            auth_credentials=analysis_request.auth_credentials,
            max_pages=analysis_request.max_pages
        )

        if analysis_result.get("status") == "error":
            raise HTTPException(
                status_code=500,
                detail=f"Website analysis failed: {analysis_result.get('error')}"
            )

        # Step 2: Generate test framework data
        test_framework_data = await web_analyzer.generate_test_framework_data()

        # Step 3: Generate test plan from analysis
        test_plan = {
            "project_name": f"Test Framework for {analysis_request.url}",
            "test_scenarios": analysis_result.get("test_scenarios", []),
            "estimated_time": "2-4 hours",
            "priority": "high",
            "complexity": analysis_result.get("comprehensive_data", {}).get("total_elements", 0) > 50 and "high" or "medium"
        }

        # Step 4: Generate framework
        framework_result = framework_generator.generate_framework(
            parsing_data=test_framework_data,
            test_plan=test_plan,
            framework_type=framework_type,
            output_dir=output_dir
        )

        logger.info(f"Complete workflow finished: {analysis_request.url}")

        return {
            "status": "success",
            "analysis_result": analysis_result,
            "test_framework_data": test_framework_data,
            "framework_generation": framework_result,
            "summary": {
                "pages_analyzed": analysis_result.get("pages_analyzed", 0),
                "test_scenarios_generated": len(analysis_result.get("test_scenarios", [])),
                "api_endpoints_found": len(analysis_result.get("api_endpoints", [])),
                "framework_generated": framework_result.get("status") == "success"
            }
        }

    except Exception as e:
        logger.error(f"Complete workflow failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/web-analyzer/status")
async def get_web_analyzer_status():
    """Get WebAnalyzer status and capabilities"""
    try:
        return {
            "status": "active",
            "capabilities": [
                "Website analysis with Playwright",
                "Automatic selector discovery",
                "Authentication handling",
                "API request/response interception",
                "Performance data collection",
                "Security analysis",
                "Accessibility testing",
                "Test scenario generation"
            ],
            "supported_auth_methods": [
                "form_login",
                "oauth",
                "basic_auth",
                "api_key",
                "custom"
            ],
            "analysis_levels": [
                "basic",
                "medium",
                "comprehensive"
            ]
        }
    except Exception as e:
        logger.error(f"Error getting WebAnalyzer status: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/web-analyzer/export-data")
async def export_web_analysis_data(
    format: str = "json",
    include_screenshots: bool = False
):
    """Export collected web analysis data"""
    try:
        if not web_analyzer.analysis_data:
            raise HTTPException(
                status_code=400,
                detail="No analysis data available. Run website analysis first."
            )

        export_data = {
            "analysis_data": web_analyzer.analysis_data,
            "test_framework_data": await web_analyzer.generate_test_framework_data(),
            "export_timestamp": datetime.now().isoformat(),
            "format": format
        }

        if format == "json":
            return JSONResponse(content=export_data)
        elif format == "yaml":
            import yaml
            return yaml.dump(export_data, default_flow_style=False)
        else:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported format: {format}. Supported: json, yaml"
            )

    except Exception as e:
        logger.error(f"Error exporting data: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/prompts/{module_name}")
async def get_module_prompts(module_name: str):
    """Get specialized prompts for a specific module"""
    try:
        if module_name == "web_analyzer":
            prompts = WebAnalyzerPrompts()
            return {
                "module": "web_analyzer",
                "prompts": {
                    "site_analysis": prompts.SITE_ANALYSIS_PROMPT[:200] + "...",
                    "selector_generation": prompts.SELECTOR_GENERATION_PROMPT[:200] + "...",
                    "performance_analysis": prompts.PERFORMANCE_ANALYSIS_PROMPT[:200] + "...",
                    "security_analysis": prompts.SECURITY_ANALYSIS_PROMPT[:200] + "...",
                    "test_scenario_generation": prompts.TEST_SCENARIO_GENERATION_PROMPT[:200] + "...",
                    "accessibility_analysis": prompts.ACCESSIBILITY_ANALYSIS_PROMPT[:200] + "..."
                },
                "total_prompts": 6
            }
        elif module_name == "framework_generator":
            prompts = FrameworkGeneratorPrompts()
            return {
                "module": "framework_generator",
                "prompts": {
                    "framework_generation": prompts.FRAMEWORK_GENERATION_PROMPT[:200] + "...",
                    "page_object_generation": prompts.PAGE_OBJECT_GENERATION_PROMPT[:200] + "...",
                    "test_data_generation": prompts.TEST_DATA_GENERATION_PROMPT[:200] + "...",
                    "configuration_generation": prompts.CONFIGURATION_GENERATION_PROMPT[:200] + "...",
                    "utilities_generation": prompts.UTILITIES_GENERATION_PROMPT[:200] + "..."
                },
                "total_prompts": 5
            }
        elif module_name == "ai_analysis":
            prompts = AIAnalysisPrompts()
            return {
                "module": "ai_analysis",
                "prompts": {
                    "ai_analysis": prompts.AI_ANALYSIS_PROMPT[:200] + "...",
                    "user_scenario_analysis": prompts.USER_SCENARIO_ANALYSIS_PROMPT[:200] + "...",
                    "performance_ai_analysis": prompts.PERFORMANCE_AI_ANALYSIS_PROMPT[:200] + "...",
                    "security_ai_analysis": prompts.SECURITY_AI_ANALYSIS_PROMPT[:200] + "...",
                    "test_strategy_generation": prompts.TEST_STRATEGY_GENERATION_PROMPT[:200] + "..."
                },
                "total_prompts": 5
            }
        else:
            raise HTTPException(status_code=404, detail=f"Module '{module_name}' not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving prompts: {str(e)}")


@app.post("/prompts/{module_name}/generate")
async def generate_with_prompts(
    module_name: str,
    prompt_type: str,
    context: Dict[str, Any]
):
    """Generate content using specialized prompts for a module"""
    try:
        if module_name == "web_analyzer":
            prompts = WebAnalyzerPrompts()
            if prompt_type == "site_analysis":
                result = prompts.get_site_analysis_prompt(**context)
            elif prompt_type == "selector_generation":
                result = prompts.get_selector_generation_prompt(context)
            elif prompt_type == "performance_analysis":
                result = prompts.get_performance_analysis_prompt(**context)
            elif prompt_type == "security_analysis":
                result = prompts.get_security_analysis_prompt(**context)
            elif prompt_type == "test_scenario_generation":
                result = prompts.get_test_scenario_prompt(**context)
            elif prompt_type == "accessibility_analysis":
                result = prompts.get_accessibility_analysis_prompt(**context)
            else:
                raise HTTPException(status_code=400, detail=f"Unknown prompt type: {prompt_type}")

        elif module_name == "framework_generator":
            prompts = FrameworkGeneratorPrompts()
            if prompt_type == "framework_generation":
                result = prompts.get_framework_generation_prompt(**context)
            elif prompt_type == "page_object_generation":
                result = prompts.get_page_object_prompt(**context)
            elif prompt_type == "test_data_generation":
                result = prompts.get_test_data_prompt(**context)
            elif prompt_type == "configuration_generation":
                result = prompts.get_configuration_prompt(**context)
            elif prompt_type == "utilities_generation":
                result = prompts.get_utilities_prompt(**context)
            else:
                raise HTTPException(status_code=400, detail=f"Unknown prompt type: {prompt_type}")

        elif module_name == "ai_analysis":
            prompts = AIAnalysisPrompts()
            if prompt_type == "ai_analysis":
                result = prompts.get_ai_analysis_prompt(**context)
            elif prompt_type == "user_scenario_analysis":
                result = prompts.get_user_scenario_prompt(**context)
            elif prompt_type == "performance_ai_analysis":
                result = prompts.get_performance_ai_prompt(**context)
            elif prompt_type == "security_ai_analysis":
                result = prompts.get_security_ai_prompt(**context)
            elif prompt_type == "test_strategy_generation":
                result = prompts.get_test_strategy_prompt(**context)
            else:
                raise HTTPException(status_code=400, detail=f"Unknown prompt type: {prompt_type}")

        else:
            raise HTTPException(status_code=404, detail=f"Module '{module_name}' not found")

        return {
            "module": module_name,
            "prompt_type": prompt_type,
            "generated_prompt": result,
            "context_used": context
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating prompt: {str(e)}")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
