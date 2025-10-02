"""
NEO Framework - Prompt Integration System
Automatic prompt usage system for all NEO services
"""

import os
import json
from typing import Dict, Any, Optional, List
from pathlib import Path
from dataclasses import dataclass
from enum import Enum


class ServiceType(Enum):
    """NEO service types"""
    CORE = "neo-core"
    PARSER = "neo-parser"
    GENERATOR = "neo-generator"
    RUNNER = "neo-runner"
    CI = "neo-ci"


@dataclass
class PromptContext:
    """Context information for prompt selection"""
    service: ServiceType
    operation: str
    data_type: str
    framework: Optional[str] = None
    priority: str = "medium"
    metadata: Dict[str, Any] = None


class PromptIntegrationSystem:
    """
    Automatic prompt integration system for NEO services
    
    This system automatically selects and applies appropriate prompts
    based on the current service context and operation being performed.
    """
    
    def __init__(self):
        self.service_prompts = {}
        self.context_mappings = {}
        self.documentation_cache = {}
        self._initialize_prompt_mappings()
    
    def _initialize_prompt_mappings(self):
        """Initialize prompt mappings for each service"""
        
        # NEO-CORE prompt mappings
        self.context_mappings[ServiceType.CORE] = {
            "web_analysis": "WEB_APP_ANALYSIS",
            "test_strategy": "TEST_STRATEGY",
            "security_analysis": "SECURITY_ANALYSIS",
            "framework_recommendation": "FRAMEWORK_RECOMMENDATION",
            "quality_assessment": "QUALITY_ASSESSMENT"
        }
        
        # NEO-PARSER prompt mappings
        self.context_mappings[ServiceType.PARSER] = {
            "element_analysis": "ELEMENT_ANALYSIS",
            "stealth_strategy": "STEALTH_STRATEGY",
            "page_structure": "PAGE_STRUCTURE_ANALYSIS",
            "content_extraction": "CONTENT_EXTRACTION",
            "error_handling": "ERROR_HANDLING",
            "performance_optimization": "PERFORMANCE_OPTIMIZATION"
        }
        
        # NEO-GENERATOR prompt mappings
        self.context_mappings[ServiceType.GENERATOR] = {
            "test_design": "TEST_CASE_DESIGN",
            "code_generation": "FRAMEWORK_CODE_GENERATION",
            "page_object_design": "PAGE_OBJECT_DESIGN",
            "test_data_strategy": "TEST_DATA_STRATEGY",
            "code_quality_review": "CODE_QUALITY_REVIEW",
            "api_test_generation": "API_TEST_GENERATION",
            "mobile_test_generation": "MOBILE_TEST_GENERATION"
        }
        
        # NEO-RUNNER prompt mappings
        self.context_mappings[ServiceType.RUNNER] = {
            "execution_strategy": "EXECUTION_STRATEGY",
            "result_analysis": "RESULT_ANALYSIS",
            "performance_analysis": "PERFORMANCE_ANALYSIS",
            "error_diagnosis": "ERROR_DIAGNOSIS",
            "optimization_recommendations": "OPTIMIZATION_RECOMMENDATIONS"
        }
        
        # NEO-CI prompt mappings
        self.context_mappings[ServiceType.CI] = {
            "pipeline_optimization": "PIPELINE_OPTIMIZATION",
            "deployment_strategy": "DEPLOYMENT_STRATEGY",
            "quality_gates": "QUALITY_GATES",
            "failure_analysis": "FAILURE_ANALYSIS",
            "integration_recommendations": "INTEGRATION_RECOMMENDATIONS"
        }
    
    def get_prompt_for_context(self, context: PromptContext) -> Optional[Dict[str, Any]]:
        """
        Get appropriate prompt based on context
        
        Args:
            context: Prompt context information
            
        Returns:
            Prompt configuration or None if not found
        """
        service_mappings = self.context_mappings.get(context.service)
        if not service_mappings:
            return None
        
        prompt_name = service_mappings.get(context.operation)
        if not prompt_name:
            return None
        
        # Load service-specific prompts
        prompt_data = self._load_service_prompts(context.service)
        if not prompt_data:
            return None
        
        prompt_config = prompt_data.get(prompt_name)
        if not prompt_config:
            return None
        
        return {
            "prompt_name": prompt_name,
            "system_prompt": prompt_config.get("system_prompt"),
            "user_prompt_template": prompt_config.get("user_prompt_template"),
            "temperature": prompt_config.get("temperature", 0.1),
            "max_tokens": prompt_config.get("max_tokens", 2000),
            "context": context.__dict__
        }
    
    def _load_service_prompts(self, service: ServiceType) -> Optional[Dict[str, Any]]:
        """Load prompts for specific service"""
        
        if service in self.service_prompts:
            return self.service_prompts[service]
        
        try:
            if service == ServiceType.CORE:
                from neo_core.prompts import NEOPrompts
                prompts_class = NEOPrompts()
            elif service == ServiceType.PARSER:
                from neo_parser.parser_prompts import ParserPrompts
                prompts_class = ParserPrompts()
            elif service == ServiceType.GENERATOR:
                from neo_generator.generator_prompts import GeneratorPrompts
                prompts_class = GeneratorPrompts()
            else:
                return None
            
            # Convert prompt objects to dictionaries
            prompt_dict = {}
            for attr_name in dir(prompts_class):
                if not attr_name.startswith('_'):
                    attr_value = getattr(prompts_class, attr_name)
                    if hasattr(attr_value, 'system_prompt'):
                        prompt_dict[attr_name] = {
                            "system_prompt": attr_value.system_prompt,
                            "user_prompt_template": attr_value.user_prompt_template,
                            "temperature": attr_value.temperature,
                            "max_tokens": attr_value.max_tokens
                        }
            
            self.service_prompts[service] = prompt_dict
            return prompt_dict
            
        except ImportError as e:
            print(f"Could not load prompts for {service.value}: {e}")
            return None
    
    def format_prompt(self, prompt_config: Dict[str, Any], data: Dict[str, Any]) -> str:
        """
        Format prompt template with provided data
        
        Args:
            prompt_config: Prompt configuration
            data: Data to fill template
            
        Returns:
            Formatted prompt string
        """
        try:
            template = prompt_config.get("user_prompt_template", "")
            return template.format(**data)
        except KeyError as e:
            print(f"Missing template variable: {e}")
            return template
        except Exception as e:
            print(f"Error formatting prompt: {e}")
            return template
    
    def get_documentation_for_technology(self, technology: str) -> Optional[str]:
        """
        Get relevant documentation for a technology/library
        
        Args:
            technology: Technology name (e.g., 'selenium', 'playwright')
            
        Returns:
            Documentation content or None
        """
        if technology in self.documentation_cache:
            return self.documentation_cache[technology]
        
        doc_content = self._fetch_documentation(technology)
        if doc_content:
            self.documentation_cache[technology] = doc_content
        
        return doc_content
    
    def _fetch_documentation(self, technology: str) -> Optional[str]:
        """Fetch documentation for specific technology"""
        
        # Documentation mappings
        doc_sources = {
            "selenium": {
                "official_docs": "https://selenium-python.readthedocs.io/",
                "best_practices": """
Selenium Best Practices:
1. Use explicit waits instead of implicit waits
2. Implement Page Object Model for maintainability
3. Use WebDriverManager for driver management
4. Prefer ID and CSS selectors over XPath
5. Handle stale element exceptions properly
6. Use proper error handling and logging
7. Implement retry mechanisms for flaky tests
8. Use data-testid attributes for reliable locators
"""
            },
            "playwright": {
                "official_docs": "https://playwright.dev/python/",
                "best_practices": """
Playwright Best Practices:
1. Use auto-waiting features instead of manual waits
2. Prefer getBy* locators for better reliability
3. Use page.expect() for assertions
4. Implement proper error handling with try-catch
5. Use fixtures for setup and teardown
6. Configure retries for flaky tests
7. Use trace viewer for debugging
8. Implement proper test isolation
"""
            },
            "jest": {
                "official_docs": "https://jestjs.io/docs/getting-started",
                "best_practices": """
Jest Best Practices:
1. Use describe blocks to group related tests
2. Use beforeEach/afterEach for setup/teardown
3. Mock external dependencies properly
4. Use meaningful test descriptions
5. Test one thing at a time
6. Use proper assertion methods
7. Configure timeouts appropriately
8. Use snapshot testing judiciously
"""
            },
            "pytest": {
                "official_docs": "https://docs.pytest.org/",
                "best_practices": """
Pytest Best Practices:
1. Use fixtures for setup and dependency injection
2. Parametrize tests for data-driven testing
3. Use proper assertion statements
4. Organize tests in classes and modules
5. Use markers for test categorization
6. Configure proper test discovery
7. Use plugins for extended functionality
8. Implement proper error handling
"""
            }
        }
        
        tech_info = doc_sources.get(technology.lower())
        if tech_info:
            return tech_info.get("best_practices", "")
        
        return None
    
    def create_context_aware_prompt(
        self,
        service: ServiceType,
        operation: str,
        data: Dict[str, Any],
        framework: Optional[str] = None
    ) -> Optional[str]:
        """
        Create context-aware prompt with documentation
        
        Args:
            service: NEO service type
            operation: Operation being performed
            data: Input data for the operation
            framework: Target framework (if applicable)
            
        Returns:
            Complete formatted prompt with context and documentation
        """
        # Create context
        context = PromptContext(
            service=service,
            operation=operation,
            data_type=type(data).__name__,
            framework=framework,
            metadata={"timestamp": str(Path().cwd())}
        )
        
        # Get appropriate prompt
        prompt_config = self.get_prompt_for_context(context)
        if not prompt_config:
            return None
        
        # Add framework documentation if applicable
        if framework:
            framework_docs = self.get_documentation_for_technology(framework)
            if framework_docs:
                data["framework_documentation"] = framework_docs
        
        # Format the prompt
        formatted_prompt = self.format_prompt(prompt_config, data)
        
        # Add context information
        context_info = f"""
CONTEXT INFORMATION:
- Service: {service.value}
- Operation: {operation}
- Framework: {framework or 'N/A'}
- Priority: {context.priority}

DOCUMENTATION REFERENCE:
{self.get_documentation_for_technology(framework) if framework else 'No framework-specific documentation'}

---

{formatted_prompt}
"""
        
        return context_info


# Global prompt integration instance
prompt_system = PromptIntegrationSystem()


# Convenience functions for each service
def get_parser_prompt(operation: str, data: Dict[str, Any]) -> Optional[str]:
    """Get parser-specific prompt"""
    return prompt_system.create_context_aware_prompt(
        ServiceType.PARSER, operation, data
    )


def get_generator_prompt(operation: str, data: Dict[str, Any], framework: str) -> Optional[str]:
    """Get generator-specific prompt"""
    return prompt_system.create_context_aware_prompt(
        ServiceType.GENERATOR, operation, data, framework
    )


def get_core_prompt(operation: str, data: Dict[str, Any]) -> Optional[str]:
    """Get core-specific prompt"""
    return prompt_system.create_context_aware_prompt(
        ServiceType.CORE, operation, data
    )


def get_runner_prompt(operation: str, data: Dict[str, Any]) -> Optional[str]:
    """Get runner-specific prompt"""
    return prompt_system.create_context_aware_prompt(
        ServiceType.RUNNER, operation, data
    )


def get_ci_prompt(operation: str, data: Dict[str, Any]) -> Optional[str]:
    """Get CI-specific prompt"""
    return prompt_system.create_context_aware_prompt(
        ServiceType.CI, operation, data
    )


# Service integration decorators
def with_prompts(service: ServiceType):
    """Decorator to automatically integrate prompts into service methods"""
    
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Extract operation name from function name
            operation = func.__name__.replace('_', '')
            
            # Get appropriate prompt if data is provided
            if 'data' in kwargs or len(args) > 0:
                data = kwargs.get('data', args[0] if args else {})
                framework = kwargs.get('framework')
                
                prompt = prompt_system.create_context_aware_prompt(
                    service, operation, data, framework
                )
                
                if prompt:
                    kwargs['ai_prompt'] = prompt
            
            return func(*args, **kwargs)
        
        return wrapper
    return decorator


# Example usage in service files:
"""
# In neo-parser/main.py:
from prompt_integration_system import with_prompts, ServiceType

@with_prompts(ServiceType.PARSER)
def parse_elements(data: dict, framework: str = None, ai_prompt: str = None):
    # ai_prompt will be automatically provided
    if ai_prompt:
        # Use AI prompt for enhanced parsing
        pass
    # Regular parsing logic
    pass

# In neo-generator/main.py:
from prompt_integration_system import with_prompts, ServiceType

@with_prompts(ServiceType.GENERATOR)
def generate_tests(data: dict, framework: str, ai_prompt: str = None):
    # ai_prompt will be automatically provided with framework documentation
    if ai_prompt:
        # Use AI prompt for better test generation
        pass
    # Regular generation logic
    pass
"""
