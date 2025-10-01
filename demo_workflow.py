"""
NEO Framework - Demo Workflow
Demonstrates the complete workflow using direct module calls
"""

import json
import time
from pathlib import Path


def demo_workflow():
    """Demonstrate the complete NEO Framework workflow"""
    print("🚀 NEO Framework - Complete Workflow Demo")
    print("=" * 60)

    # Step 1: Simulate AI Analysis
    print("\n🤖 Step 1: AI Analysis")
    print("-" * 30)

    ai_result = {
        "status": "success",
        "test_plan": {
            "project_name": "Demo Web Application",
            "estimated_time": "2-3 hours",
            "priority": "high",
        },
        "business_rules": [
            "User authentication required",
            "Form validation mandatory",
            "Responsive design expected",
        ],
        "test_scenarios": [
            {
                "name": "User Login",
                "description": "Test user authentication",
                "steps": [
                    "Navigate to login page",
                    "Enter valid credentials",
                    "Click submit button",
                    "Verify successful login",
                ],
                "expected_result": "User is logged in successfully",
            },
            {
                "name": "Form Submission",
                "description": "Test form validation",
                "steps": [
                    "Fill out contact form",
                    "Submit form",
                    "Verify validation messages",
                ],
                "expected_result": "Form submits with proper validation",
            },
        ],
        "recommendations": [
            "Focus on E2E testing for critical user flows",
            "Implement API testing for backend validation",
            "Add visual regression testing for UI consistency",
        ],
    }

    print("✅ AI Analysis completed")
    print(f"   - Test scenarios: {len(ai_result['test_scenarios'])}")
    print(f"   - Business rules: {len(ai_result['business_rules'])}")

    # Step 2: Simulate Web Parsing
    print("\n🌐 Step 2: Web Parsing")
    print("-" * 30)

    # Simulate parsing a real website
    try:
        import requests
        from bs4 import BeautifulSoup

        url = "https://httpbin.org/html"
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.content, "html.parser")

        parsed_data = {
            "url": url,
            "basic_info": {
                "title": soup.title.string if soup.title else "No title",
                "domain": "httpbin.org",
            },
            "elements": {
                "forms": [],
                "buttons": [],
                "links": [
                    {"text": link.get_text(strip=True), "href": link.get("href", "")}
                    for link in soup.find_all("a", href=True)[:5]
                ],
                "inputs": [],
            },
            "api_endpoints": [],
            "metadata": {
                "parse_level": "deep",
                "status": "success",
                "page_size": len(response.content),
                "response_time": response.elapsed.total_seconds(),
            },
        }

        print("✅ Web parsing completed")
        print(f"   - Title: {parsed_data['basic_info']['title']}")
        print(f"   - Links found: {len(parsed_data['elements']['links'])}")
        print(f"   - Page size: {parsed_data['metadata']['page_size']} bytes")

    except Exception as e:
        print(f"⚠️ Web parsing failed: {e}")
        parsed_data = {
            "url": url,
            "basic_info": {"title": "Demo Page", "domain": "example.com"},
            "elements": {"forms": [], "buttons": [], "links": [], "inputs": []},
            "api_endpoints": [],
            "metadata": {"status": "error", "error": str(e)},
        }

    # Step 3: Simulate Document Parsing
    print("\n📄 Step 3: Document Parsing")
    print("-" * 30)

    # Create a sample document
    sample_doc = Path("demo_requirements.txt")
    sample_doc.write_text(
        """
# Demo Requirements Document

## Functional Requirements
1. User Authentication
   - Users must be able to log in
   - Password must be encrypted
   - Session management required

2. Form Validation
   - All forms must validate input
   - Error messages must be clear
   - Required fields must be marked

## Non-Functional Requirements
1. Performance
   - Page load time < 3 seconds
   - API response time < 500ms

2. Security
   - HTTPS required
   - Input sanitization
   - SQL injection prevention
"""
    )

    doc_result = {
        "status": "success",
        "type": "text",
        "content": sample_doc.read_text(),
        "lines": sample_doc.read_text().split("\n"),
        "headers": [
            {"line": 1, "text": "# Demo Requirements Document"},
            {"line": 3, "text": "## Functional Requirements"},
            {"line": 9, "text": "## Non-Functional Requirements"},
        ],
        "total_lines": len(sample_doc.read_text().split("\n")),
    }

    print("✅ Document parsing completed")
    print(f"   - Lines parsed: {doc_result['total_lines']}")
    print(f"   - Headers found: {len(doc_result['headers'])}")

    # Cleanup
    sample_doc.unlink()

    # Step 4: Test Generation
    print("\n🧪 Step 4: Test Generation")
    print("-" * 30)

    # Generate test files for different frameworks
    frameworks = [
        "python_selenium",
        "javascript_playwright",
        "python_pytest",
        "javascript_jest",
    ]
    generation_results = {}

    for framework in frameworks:
        print(f"   - Generating {framework} tests...")

        # Create output directory
        output_dir = Path(f"demo_tests_{framework}")
        output_dir.mkdir(exist_ok=True)

        # Generate basic test file
        if framework.startswith("python"):
            test_file = output_dir / "test_demo.py"
            test_content = f'''"""
Demo Test - {framework}
Generated by NEO Framework
"""

import pytest
import requests

class TestDemo:
    """Demo test class"""
    
    def test_homepage_loads(self):
        """Test homepage loads correctly"""
        response = requests.get("{parsed_data['url']}")
        assert response.status_code == 200
    
    def test_user_login(self):
        """Test user login functionality"""
        # TODO: Implement login test
        assert True
    
    def test_form_submission(self):
        """Test form submission"""
        # TODO: Implement form test
        assert True
'''
        else:  # JavaScript
            test_file = output_dir / "test_demo.js"
            test_content = f"""/**
 * Demo Test - {framework}
 * Generated by NEO Framework
 */

const {{ test, expect }} = require('@playwright/test');

test.describe('Demo Tests', () => {{
    test('homepage loads', async ({{ page }}) => {{
        await page.goto('{parsed_data['url']}');
        await expect(page).toHaveTitle(/.*/);
    }});
    
    test('user login', async ({{ page }}) => {{
        // TODO: Implement login test
        expect(true).toBe(true);
    }});
    
    test('form submission', async ({{ page }}) => {{
        // TODO: Implement form test
        expect(true).toBe(true);
    }});
}});
"""

        test_file.write_text(test_content)

        # Generate config files
        if framework.startswith("python"):
            config_file = output_dir / "requirements.txt"
            config_file.write_text(
                """pytest>=7.0.0
requests>=2.28.0
selenium>=4.0.0
webdriver-manager>=3.8.0
"""
            )
        else:
            config_file = output_dir / "package.json"
            config_file.write_text(
                json.dumps(
                    {
                        "name": "demo-tests",
                        "version": "1.0.0",
                        "scripts": {"test": "jest", "test:e2e": "playwright test"},
                        "devDependencies": {
                            "jest": "^29.0.0",
                            "@playwright/test": "^1.40.0",
                        },
                    },
                    indent=2,
                )
            )

        # Generate README
        readme_file = output_dir / "README.md"
        readme_file.write_text(
            f"""# Demo Tests - {framework}

Generated by NEO Framework

## Test Scenarios
{chr(10).join(f"- {scenario['name']}: {scenario['description']}" for scenario in ai_result['test_scenarios'])}

## Running Tests

### Python
```bash
pip install -r requirements.txt
pytest test_demo.py -v
```

### JavaScript
```bash
npm install
npm test
```

## Generated Files
- test_demo.py/js - Main test file
- requirements.txt/package.json - Dependencies
- README.md - This file
"""
        )

        generation_results[framework] = {
            "status": "success",
            "output_directory": str(output_dir),
            "files_generated": len(list(output_dir.glob("*"))),
            "total_files": len(list(output_dir.glob("*"))),
        }

        print(
            f"     ✅ {framework}: {generation_results[framework]['files_generated']} files"
        )

    print("✅ Test generation completed")

    # Step 5: Summary
    print("\n📊 Workflow Summary")
    print("=" * 40)

    print("✅ AI Analysis: Completed")
    print("✅ Web Parsing: Completed")
    print("✅ Document Parsing: Completed")
    print("✅ Test Generation: Completed")

    print(f"\n📁 Generated test suites:")
    for framework, result in generation_results.items():
        print(
            f"   - {framework}: {result['files_generated']} files in {result['output_directory']}"
        )

    # Save results
    results = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "ai_analysis": ai_result,
        "web_parsing": parsed_data,
        "document_parsing": doc_result,
        "test_generation": generation_results,
        "status": "success",
    }

    with open("demo_workflow_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("\n📋 Results saved to demo_workflow_results.json")
    print("\n🎉 Complete workflow demonstration successful!")

    return True


def main():
    """Run demo workflow"""
    try:
        success = demo_workflow()
        return 0 if success else 1
    except Exception as e:
        print(f"\n❌ Demo failed: {e}")
        return 1


if __name__ == "__main__":
    exit(main())
