"""
NEO Core - AI Analyzer Module
"""

import os
from typing import Dict, Any, List, Optional
from openai import OpenAI
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
import yaml
import json
from pathlib import Path
from prompts import NEOPrompts, AnalysisRules, PromptTemplate


class AIAnalyzer:
    """AI analyzer for project analysis and test planning"""

    def __init__(self, openai_api_key: Optional[str] = None):
        """Initialize AI analyzer with OpenAI API key"""
        self.api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key is required")

        self.client = OpenAI(api_key=self.api_key)
        self.llm = ChatOpenAI(
            model="gpt-3.5-turbo", temperature=0.1, openai_api_key=self.api_key
        )
        self.prompts = NEOPrompts()
        self.rules = AnalysisRules()

    def _analyze_with_prompt(
        self, prompt_name: str, context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Analyze using specialized prompt template"""
        try:
            prompt_template = self.prompts.get_prompt(prompt_name)

            # Format the user prompt with context data
            user_prompt = prompt_template.user_prompt_template.format(**context)

            # Create messages
            messages = [
                SystemMessage(content=prompt_template.system_prompt),
                HumanMessage(content=user_prompt),
            ]

            # Get AI response with prompt-specific settings
            llm_with_settings = ChatOpenAI(
                model="gpt-3.5-turbo",
                temperature=prompt_template.temperature,
                max_tokens=prompt_template.max_tokens,
                openai_api_key=self.api_key,
            )

            response = llm_with_settings(messages)

            # Try to parse as JSON, fallback to text
            try:
                return json.loads(response.content)
            except json.JSONDecodeError:
                return {"analysis": response.content, "format": "text"}

        except Exception as e:
            return {"error": str(e), "prompt_used": prompt_name}

    def analyze_project(self, project_config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze project and generate test plan using AI
        """
        try:
            # Prepare context for AI
            context = self._prepare_context(project_config)

            # Generate test plan using AI
            test_plan = self._generate_test_plan(context)

            # Analyze business logic
            business_rules = self._extract_business_rules(context)

            # Generate test scenarios
            test_scenarios = self._generate_test_scenarios(context, business_rules)

            return {
                "status": "success",
                "test_plan": test_plan,
                "business_rules": business_rules,
                "test_scenarios": test_scenarios,
                "recommendations": self._generate_recommendations(context),
                "metadata": {
                    "analysis_timestamp": self._get_timestamp(),
                    "model_used": "gpt-3.5-turbo",
                    "confidence_score": 0.85,
                },
            }

        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "fallback": self._generate_fallback_plan(project_config),
            }

    def _prepare_context(self, project_config: Dict[str, Any]) -> str:
        """Prepare context string for AI analysis"""
        context_parts = []

        # Project basic info
        context_parts.append(f"Project: {project_config.get('name', 'Unknown')}")
        context_parts.append(f"URL: {project_config.get('url', 'Not provided')}")

        # Documentation
        if project_config.get("documentation"):
            docs = project_config["documentation"]
            context_parts.append("Documentation available:")
            for doc_type, doc_url in docs.items():
                context_parts.append(f"- {doc_type}: {doc_url}")

        # Settings
        if project_config.get("settings"):
            settings = project_config["settings"]
            context_parts.append("Settings:")
            for key, value in settings.items():
                context_parts.append(f"- {key}: {value}")

        return "\n".join(context_parts)

    def _generate_test_plan(self, context: str) -> Dict[str, Any]:
        """Generate test plan using AI"""
        system_prompt = """You are an expert QA automation engineer. 
        Analyze the project context and generate a comprehensive test plan.
        Focus on:
        1. Critical user journeys
        2. API endpoints that need testing
        3. UI elements that require validation
        4. Performance considerations
        5. Security aspects
        
        Return a JSON response with the following structure:
        {
            "priority": "high/medium/low",
            "estimated_time": "X hours",
            "test_types": ["e2e", "api", "load", "security"],
            "critical_paths": ["list of critical user journeys"],
            "api_endpoints": ["list of important API endpoints"],
            "ui_elements": ["list of key UI elements to test"]
        }"""

        human_prompt = (
            f"Project context:\n{context}\n\nGenerate a test plan for this project."
        )

        try:
            response = self.llm.invoke(
                [
                    SystemMessage(content=system_prompt),
                    HumanMessage(content=human_prompt),
                ]
            )

            # Try to parse JSON response
            content = response.content
            if content.startswith("```json"):
                content = content[7:-3]
            elif content.startswith("```"):
                content = content[3:-3]

            return json.loads(content)

        except Exception as e:
            # Fallback to basic plan
            return {
                "priority": "high",
                "estimated_time": "2-3 hours",
                "test_types": ["e2e", "api"],
                "critical_paths": ["Login", "Main navigation", "Core functionality"],
                "api_endpoints": ["Authentication", "Data retrieval"],
                "ui_elements": ["Login form", "Navigation menu", "Main content area"],
            }

    def _extract_business_rules(self, context: str) -> List[str]:
        """Extract business rules from project context"""
        system_prompt = """You are a business analyst. 
        Extract business rules and requirements from the project context.
        Focus on:
        1. User authentication requirements
        2. Data validation rules
        3. Business logic constraints
        4. User permission levels
        5. Workflow requirements
        
        Return a JSON array of business rules."""

        human_prompt = f"Project context:\n{context}\n\nExtract business rules."

        try:
            response = self.llm.invoke(
                [
                    SystemMessage(content=system_prompt),
                    HumanMessage(content=human_prompt),
                ]
            )

            content = response.content
            if content.startswith("```json"):
                content = content[7:-3]
            elif content.startswith("```"):
                content = content[3:-3]

            return json.loads(content)

        except Exception as e:
            return [
                "Users must authenticate before accessing protected areas",
                "Form validation is required for all user inputs",
                "Data must be validated on both client and server side",
            ]

    def _generate_test_scenarios(
        self, context: str, business_rules: List[str]
    ) -> List[Dict[str, Any]]:
        """Generate detailed test scenarios"""
        system_prompt = """You are a test scenario generator.
        Create detailed test scenarios based on the project context and business rules.
        Each scenario should include:
        1. Scenario name
        2. Description
        3. Steps to execute
        4. Expected results
        5. Priority level
        
        Return a JSON array of test scenarios."""

        rules_text = "\n".join([f"- {rule}" for rule in business_rules])
        human_prompt = f"""Project context:
{context}

Business rules:
{rules_text}

Generate detailed test scenarios."""

        try:
            response = self.llm.invoke(
                [
                    SystemMessage(content=system_prompt),
                    HumanMessage(content=human_prompt),
                ]
            )

            content = response.content
            if content.startswith("```json"):
                content = content[7:-3]
            elif content.startswith("```"):
                content = content[3:-3]

            return json.loads(content)

        except Exception as e:
            return [
                {
                    "name": "User Login",
                    "description": "Test user authentication functionality",
                    "steps": [
                        "Navigate to login page",
                        "Enter valid credentials",
                        "Click login button",
                        "Verify successful login",
                    ],
                    "expected_result": "User is logged in and redirected to dashboard",
                    "priority": "high",
                },
                {
                    "name": "Form Validation",
                    "description": "Test form validation for required fields",
                    "steps": [
                        "Navigate to form page",
                        "Submit form without required fields",
                        "Verify validation messages appear",
                        "Fill required fields and submit",
                        "Verify successful submission",
                    ],
                    "expected_result": "Validation works correctly",
                    "priority": "medium",
                },
            ]

    def _generate_recommendations(self, context: str) -> List[str]:
        """Generate recommendations for testing approach"""
        return [
            "Start with critical user journeys (login, main functionality)",
            "Implement API testing for all backend endpoints",
            "Add visual regression testing for UI consistency",
            "Consider performance testing for high-traffic scenarios",
            "Implement security testing for authentication and data protection",
        ]

    def _generate_fallback_plan(self, project_config: Dict[str, Any]) -> Dict[str, Any]:
        """Generate fallback plan when AI fails"""
        return {
            "test_plan": {
                "priority": "high",
                "estimated_time": "2-3 hours",
                "test_types": ["e2e", "api"],
                "critical_paths": ["Login", "Main navigation", "Core functionality"],
                "api_endpoints": ["Authentication", "Data retrieval"],
                "ui_elements": ["Login form", "Navigation menu", "Main content area"],
            },
            "business_rules": [
                "Users must authenticate before accessing protected areas",
                "Form validation is required for all user inputs",
            ],
            "test_scenarios": [
                {
                    "name": "Basic Functionality",
                    "description": "Test basic application functionality",
                    "priority": "high",
                }
            ],
        }

    # Specialized Analysis Methods using NEO Prompts

    def analyze_web_application(
        self, parsed_data: Dict[str, Any], business_context: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Specialized web application analysis using dedicated prompt"""
        context = {
            "application_data": json.dumps(parsed_data, indent=2),
            "business_context": json.dumps(business_context or {}, indent=2),
        }
        return self._analyze_with_prompt("web_app_analysis", context)

    def generate_test_strategy(self, project_details: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive test strategy"""
        context = {
            "tech_stack": project_details.get("technology_stack", "Unknown"),
            "app_type": project_details.get("application_type", "Web Application"),
            "team_size": project_details.get("team_size", "Small (2-5)"),
            "timeline": project_details.get("timeline", "3-6 months"),
            "budget": project_details.get("budget_constraints", "Medium"),
            "parsed_data": json.dumps(project_details.get("parsed_data", {}), indent=2),
            "requirements": json.dumps(
                project_details.get("requirements", {}), indent=2
            ),
        }
        return self._analyze_with_prompt("test_strategy", context)

    def recommend_frameworks(self, project_context: Dict[str, Any]) -> Dict[str, Any]:
        """Recommend optimal testing frameworks"""
        context = {
            "tech_stack": json.dumps(
                project_context.get("technology_stack", {}), indent=2
            ),
            "team_skills": json.dumps(project_context.get("team_skills", {}), indent=2),
            "requirements": json.dumps(
                project_context.get("requirements", {}), indent=2
            ),
            "constraints": json.dumps(project_context.get("constraints", {}), indent=2),
            "app_type": project_context.get("application_type", "Web Application"),
        }
        return self._analyze_with_prompt("framework_selection", context)

    def analyze_security(self, security_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze security aspects"""
        context = {
            "security_model": json.dumps(
                security_data.get("security_model", {}), indent=2
            ),
            "auth_methods": json.dumps(
                security_data.get("authentication", {}), indent=2
            ),
            "data_handling": json.dumps(
                security_data.get("data_handling", {}), indent=2
            ),
            "api_endpoints": json.dumps(
                security_data.get("api_endpoints", {}), indent=2
            ),
            "compliance": json.dumps(
                security_data.get("compliance_requirements", {}), indent=2
            ),
        }
        return self._analyze_with_prompt("security_analysis", context)

    def get_available_analysis_types(self) -> List[str]:
        """Get list of available analysis types"""
        return self.prompts.list_available_prompts()

    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime

        return datetime.now().isoformat()
