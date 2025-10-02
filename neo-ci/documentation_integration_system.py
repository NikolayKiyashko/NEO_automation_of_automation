"""
NEO Framework - Documentation Integration System
Automatic documentation retrieval and integration for libraries and technologies
"""

import json
import asyncio
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from enum import Enum
import requests


class DocumentationType(Enum):
    """Types of documentation"""
    API_REFERENCE = "api_reference"
    BEST_PRACTICES = "best_practices"
    EXAMPLES = "examples"
    TROUBLESHOOTING = "troubleshooting"
    GETTING_STARTED = "getting_started"


@dataclass
class DocumentationSource:
    """Documentation source configuration"""
    name: str
    library_id: str
    topics: List[str]
    priority: int = 1
    cache_duration: int = 3600  # seconds


class DocumentationIntegrationSystem:
    """
    Automatic documentation integration system
    
    Provides real-time access to library documentation, best practices,
    and code examples for improved AI assistance.
    """
    
    def __init__(self):
        self.documentation_cache = {}
        self.library_mappings = {}
        self.context7_client = None
        self._initialize_library_mappings()
    
    def _initialize_library_mappings(self):
        """Initialize library mappings for NEO services"""
        
        # Core libraries used across NEO services
        self.library_mappings = {
            # Web Automation
            "selenium": {
                "library_id": "/seleniumhq/selenium",
                "topics": ["best practices", "webdriver", "locators", "waits"],
                "priority": 1
            },
            "playwright": {
                "library_id": "/microsoft/playwright",
                "topics": ["best practices", "locators", "auto-waiting", "testing"],
                "priority": 1
            },
            "undetected-chromedriver": {
                "library_id": "/ultrafunkamsterdam/undetected-chromedriver",
                "topics": ["stealth", "bot detection", "configuration"],
                "priority": 2
            },
            
            # Testing Frameworks
            "pytest": {
                "library_id": "/pytest-dev/pytest",
                "topics": ["fixtures", "parametrize", "best practices", "plugins"],
                "priority": 1
            },
            "jest": {
                "library_id": "/jestjs/jest",
                "topics": ["testing", "mocking", "assertions", "configuration"],
                "priority": 1
            },
            
            # Web Scraping & Parsing
            "beautifulsoup4": {
                "library_id": "/wention/beautifulsoup4",
                "topics": ["parsing", "selectors", "navigation", "extraction"],
                "priority": 2
            },
            "requests": {
                "library_id": "/psf/requests",
                "topics": ["http", "sessions", "authentication", "best practices"],
                "priority": 2
            },
            
            # AI & ML
            "openai": {
                "library_id": "/openai/openai-python",
                "topics": ["api", "chat completion", "embeddings", "best practices"],
                "priority": 1
            },
            
            # Infrastructure
            "docker": {
                "library_id": "/docker/docker-py",
                "topics": ["containers", "images", "networking", "compose"],
                "priority": 2
            },
            "kubernetes": {
                "library_id": "/kubernetes-client/python",
                "topics": ["deployment", "services", "configuration", "monitoring"],
                "priority": 3
            },
            
            # CI/CD
            "github-actions": {
                "library_id": "/actions/toolkit",
                "topics": ["workflows", "actions", "secrets", "best practices"],
                "priority": 2
            }
        }
    
    async def get_documentation(
        self,
        library: str,
        topic: Optional[str] = None,
        doc_type: DocumentationType = DocumentationType.BEST_PRACTICES
    ) -> Optional[Dict[str, Any]]:
        """
        Get documentation for a library
        
        Args:
            library: Library name (e.g., 'selenium', 'playwright')
            topic: Specific topic to focus on
            doc_type: Type of documentation needed
            
        Returns:
            Documentation content or None
        """
        # Check cache first
        cache_key = f"{library}_{topic}_{doc_type.value}"
        if cache_key in self.documentation_cache:
            return self.documentation_cache[cache_key]
        
        # Get library mapping
        lib_config = self.library_mappings.get(library.lower())
        if not lib_config:
            return await self._fallback_documentation(library, topic, doc_type)
        
        try:
            # Use Context7 integration if available
            doc_content = await self._fetch_from_context7(
                lib_config["library_id"],
                topic or doc_type.value,
                1000
            )
            
            if doc_content:
                # Process and structure the documentation
                structured_doc = self._structure_documentation(doc_content, doc_type)
                
                # Cache the result
                self.documentation_cache[cache_key] = structured_doc
                
                return structured_doc
            
        except Exception as e:
            print(f"Error fetching documentation for {library}: {e}")
        
        # Fallback to static documentation
        return await self._fallback_documentation(library, topic, doc_type)
    
    async def _fetch_from_context7(
        self,
        library_id: str,
        topic: str,
        max_tokens: int = 1000
    ) -> Optional[Dict[str, Any]]:
        """Fetch documentation from Context7 (simulated)"""
        
        # This would be replaced with actual Context7 API call
        # For now, return structured documentation based on library
        
        if "selenium" in library_id:
            return {
                "library": "Selenium",
                "topic": topic,
                "content": {
                    "best_practices": [
                        "Use explicit waits instead of implicit waits",
                        "Implement Page Object Model for maintainability",
                        "Use WebDriverManager for driver management",
                        "Prefer ID and CSS selectors over XPath",
                        "Handle stale element exceptions properly",
                        "Use proper error handling and logging",
                        "Implement retry mechanisms for flaky tests",
                        "Use data-testid attributes for reliable locators"
                    ],
                    "code_examples": [
                        {
                            "title": "Explicit Wait Example",
                            "code": """
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

wait = WebDriverWait(driver, 10)
element = wait.until(EC.presence_of_element_located((By.ID, "myElement")))
"""
                        },
                        {
                            "title": "Page Object Pattern",
                            "code": """
class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def login(self, username, password):
        username_field = self.wait.until(
            EC.presence_of_element_located((By.ID, "username"))
        )
        username_field.send_keys(username)
        
        password_field = self.driver.find_element(By.ID, "password")
        password_field.send_keys(password)
        
        submit_button = self.driver.find_element(By.ID, "submit")
        submit_button.click()
"""
                        }
                    ],
                    "common_issues": [
                        {
                            "issue": "StaleElementReferenceException",
                            "solution": "Re-locate the element after page changes"
                        },
                        {
                            "issue": "ElementNotInteractableException",
                            "solution": "Wait for element to be clickable before interaction"
                        }
                    ]
                }
            }
        
        elif "playwright" in library_id:
            return {
                "library": "Playwright",
                "topic": topic,
                "content": {
                    "best_practices": [
                        "Use auto-waiting features instead of manual waits",
                        "Prefer getBy* locators for better reliability",
                        "Use page.expect() for assertions",
                        "Implement proper error handling with try-catch",
                        "Use fixtures for setup and teardown",
                        "Configure retries for flaky tests",
                        "Use trace viewer for debugging",
                        "Implement proper test isolation"
                    ],
                    "code_examples": [
                        {
                            "title": "Modern Locators",
                            "code": """
# Prefer these modern locators
page.get_by_role("button", name="Submit")
page.get_by_label("Username")
page.get_by_placeholder("Enter your email")
page.get_by_text("Welcome")

# Instead of CSS/XPath
page.locator("#submit-button")
page.locator("//button[@id='submit']")
"""
                        },
                        {
                            "title": "Auto-waiting Example",
                            "code": """
# Playwright automatically waits for elements
page.click("button")  # Waits for button to be clickable
page.fill("input", "text")  # Waits for input to be ready
page.expect(page.locator(".result")).to_be_visible()  # Waits for element
"""
                        }
                    ]
                }
            }
        
        return None
    
    async def _fallback_documentation(
        self,
        library: str,
        topic: Optional[str],
        doc_type: DocumentationType
    ) -> Dict[str, Any]:
        """Fallback documentation when Context7 is not available"""
        
        fallback_docs = {
            "selenium": {
                "best_practices": [
                    "Use WebDriverWait for explicit waits",
                    "Implement Page Object Model",
                    "Use stable locators (ID > CSS > XPath)",
                    "Handle exceptions properly",
                    "Use WebDriverManager for driver setup"
                ],
                "common_patterns": {
                    "wait_for_element": "WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, 'element')))",
                    "page_object": "Create classes to represent pages with methods for interactions"
                }
            },
            "playwright": {
                "best_practices": [
                    "Use modern getBy* locators",
                    "Leverage auto-waiting capabilities",
                    "Use page.expect() for assertions",
                    "Implement proper test isolation",
                    "Use fixtures for setup/teardown"
                ],
                "common_patterns": {
                    "modern_locator": "page.get_by_role('button', name='Submit')",
                    "auto_wait": "page.click('button')  # Automatically waits"
                }
            },
            "pytest": {
                "best_practices": [
                    "Use fixtures for dependency injection",
                    "Parametrize tests for data-driven testing",
                    "Use proper assertion statements",
                    "Organize tests logically",
                    "Use markers for categorization"
                ]
            },
            "jest": {
                "best_practices": [
                    "Use describe blocks for grouping",
                    "Use beforeEach/afterEach for setup",
                    "Mock external dependencies",
                    "Write descriptive test names",
                    "Use proper assertion methods"
                ]
            }
        }
        
        lib_docs = fallback_docs.get(library.lower(), {})
        
        return {
            "library": library,
            "topic": topic or "general",
            "source": "fallback",
            "content": lib_docs
        }
    
    def _structure_documentation(
        self,
        raw_content: Dict[str, Any],
        doc_type: DocumentationType
    ) -> Dict[str, Any]:
        """Structure raw documentation content"""
        
        structured = {
            "library": raw_content.get("library"),
            "topic": raw_content.get("topic"),
            "type": doc_type.value,
            "content": raw_content.get("content", {}),
            "timestamp": "2025-10-02",  # Would use actual timestamp
            "source": "context7"
        }
        
        # Add relevance scoring
        content = structured["content"]
        if isinstance(content, dict):
            if "best_practices" in content:
                structured["relevance_score"] = 0.9
            elif "code_examples" in content:
                structured["relevance_score"] = 0.8
            else:
                structured["relevance_score"] = 0.7
        
        return structured
    
    def get_library_recommendations(self, context: str) -> List[str]:
        """Get library recommendations based on context"""
        
        recommendations = {
            "web_automation": ["selenium", "playwright", "undetected-chromedriver"],
            "testing": ["pytest", "jest"],
            "parsing": ["beautifulsoup4", "requests"],
            "ai_analysis": ["openai"],
            "infrastructure": ["docker", "kubernetes"],
            "cicd": ["github-actions"]
        }
        
        return recommendations.get(context.lower(), [])
    
    def create_documentation_enhanced_prompt(
        self,
        base_prompt: str,
        libraries: List[str],
        context: str = "general"
    ) -> str:
        """Create prompt enhanced with relevant documentation"""
        
        enhanced_prompt = base_prompt + "\n\nRELEVANT DOCUMENTATION:\n"
        
        for library in libraries:
            # This would fetch actual documentation
            doc_info = self.library_mappings.get(library.lower())
            if doc_info:
                enhanced_prompt += f"\n{library.upper()} BEST PRACTICES:\n"
                
                # Add fallback documentation
                if library.lower() == "selenium":
                    enhanced_prompt += """
- Use explicit waits: WebDriverWait(driver, 10).until(EC.presence_of_element_located())
- Implement Page Object Model for maintainability
- Prefer ID and CSS selectors over XPath
- Handle StaleElementReferenceException properly
- Use WebDriverManager for driver setup
"""
                elif library.lower() == "playwright":
                    enhanced_prompt += """
- Use modern locators: page.get_by_role(), page.get_by_label()
- Leverage auto-waiting: page.click() waits automatically
- Use page.expect() for assertions
- Implement proper test isolation with fixtures
- Use trace viewer for debugging
"""
                elif library.lower() == "pytest":
                    enhanced_prompt += """
- Use fixtures for dependency injection and setup
- Parametrize tests: @pytest.mark.parametrize
- Use proper assertion statements (assert x == y)
- Organize tests in classes and modules
- Use markers for test categorization
"""
        
        enhanced_prompt += "\nPlease incorporate these best practices in your recommendations.\n"
        
        return enhanced_prompt


# Global documentation system instance
doc_system = DocumentationIntegrationSystem()


# Convenience functions
async def get_selenium_docs(topic: str = "best practices") -> Dict[str, Any]:
    """Get Selenium documentation"""
    return await doc_system.get_documentation("selenium", topic)


async def get_playwright_docs(topic: str = "best practices") -> Dict[str, Any]:
    """Get Playwright documentation"""
    return await doc_system.get_documentation("playwright", topic)


async def get_pytest_docs(topic: str = "fixtures") -> Dict[str, Any]:
    """Get Pytest documentation"""
    return await doc_system.get_documentation("pytest", topic)


def enhance_prompt_with_docs(prompt: str, libraries: List[str]) -> str:
    """Enhance prompt with documentation"""
    return doc_system.create_documentation_enhanced_prompt(prompt, libraries)


# Integration with prompt system
class DocumentationEnhancedPromptSystem:
    """Enhanced prompt system with automatic documentation integration"""
    
    def __init__(self):
        self.doc_system = doc_system
    
    async def create_enhanced_prompt(
        self,
        base_prompt: str,
        service_context: str,
        libraries: Optional[List[str]] = None
    ) -> str:
        """Create prompt enhanced with relevant documentation"""
        
        if not libraries:
            libraries = self.doc_system.get_library_recommendations(service_context)
        
        enhanced_prompt = base_prompt
        
        # Add documentation for each library
        for library in libraries[:3]:  # Limit to top 3 for token efficiency
            try:
                docs = await self.doc_system.get_documentation(library)
                if docs and docs.get("content"):
                    enhanced_prompt += f"\n\n{library.upper()} DOCUMENTATION:\n"
                    
                    content = docs["content"]
                    if isinstance(content, dict):
                        if "best_practices" in content:
                            enhanced_prompt += "Best Practices:\n"
                            for practice in content["best_practices"][:5]:
                                enhanced_prompt += f"- {practice}\n"
                        
                        if "code_examples" in content:
                            enhanced_prompt += "\nCode Examples:\n"
                            for example in content["code_examples"][:2]:
                                enhanced_prompt += f"```{example.get('title', 'Example')}:\n{example.get('code', '')}\n```\n"
            
            except Exception as e:
                print(f"Error adding docs for {library}: {e}")
        
        enhanced_prompt += "\n\nPlease incorporate these best practices and patterns in your response."
        
        return enhanced_prompt


# Global enhanced prompt system
enhanced_prompt_system = DocumentationEnhancedPromptSystem()
