"""
Test script for NEO Generator Service
"""

import json
from test_generator import TestGenerator


def test_generator():
    """Test the test generator with sample data"""

    print("🧪 Testing NEO Test Generator")
    print("=" * 50)

    # Sample project data (from parser)
    project_data = {
        "name": "Sample Web Application",
        "url": "https://httpbin.org",
        "basic_info": {"title": "Sample App", "domain": "httpbin.org"},
        "elements": {
            "forms": [
                {
                    "action": "/post",
                    "method": "POST",
                    "inputs": [
                        {"name": "username", "type": "text", "required": True},
                        {"name": "password", "type": "password", "required": True},
                    ],
                }
            ],
            "buttons": [
                {"text": "Submit", "type": "submit", "class": ["btn", "btn-primary"]}
            ],
            "links": [
                {"text": "Home", "href": "/", "class": ["nav-link"]},
                {"text": "About", "href": "/about", "class": ["nav-link"]},
            ],
        },
        "api_endpoints": [
            {"url": "/api/users", "method": "GET", "type": "api_call"},
            {"url": "/api/login", "method": "POST", "type": "api_call"},
        ],
    }

    # Sample test plan (from AI analyzer)
    test_plan = {
        "test_types": ["e2e", "api"],
        "test_scenarios": [
            {
                "name": "User Login",
                "description": "Test user login functionality",
                "steps": [
                    "Navigate to login page",
                    "Enter username and password",
                    "Click submit button",
                    "Verify successful login",
                ],
                "expected_result": "User is logged in successfully",
            },
            {
                "name": "Homepage Navigation",
                "description": "Test homepage loads correctly",
                "steps": [
                    "Navigate to homepage",
                    "Verify page title",
                    "Check navigation links",
                ],
                "expected_result": "Homepage loads with all elements",
            },
            {
                "name": "API User List",
                "description": "Test API endpoint for user list",
                "steps": [
                    "Send GET request to /api/users",
                    "Verify response status",
                    "Check response data structure",
                ],
                "expected_result": "API returns user list successfully",
            },
        ],
        "timestamp": "2024-01-01T00:00:00Z",
    }

    # Test different frameworks
    frameworks = [
        "python_selenium",
        "javascript_playwright",
        "python_pytest",
        "javascript_jest",
    ]

    for framework in frameworks:
        print(f"\n🔧 Testing framework: {framework}")
        print("-" * 30)

        try:
            generator = TestGenerator()
            result = generator.generate_tests(
                project_data=project_data,
                test_plan=test_plan,
                framework=framework,
                output_dir=f"generated_tests_{framework}",
            )

            if result["status"] == "success":
                print(f"✅ Generation successful!")
                print(f"📁 Output directory: {result['output_directory']}")
                print(f"📄 Files generated: {result['total_files']}")

                # Show generated files
                for file_info in result["generated_files"]:
                    print(
                        f"  - {file_info['file_name']} ({file_info.get('test_type', 'unknown')})"
                    )

                # Save result to file
                result_file = f"generator_result_{framework}.json"
                with open(result_file, "w", encoding="utf-8") as f:
                    json.dump(result, f, indent=2, ensure_ascii=False)
                print(f"📋 Result saved to: {result_file}")

            else:
                print(f"❌ Generation failed: {result['error']}")

        except Exception as e:
            print(f"❌ Error: {e}")

    print(f"\n" + "=" * 50)
    print("✅ Generator testing completed!")


def test_individual_components():
    """Test individual components of the generator"""

    print("\n🔍 Testing Individual Components")
    print("=" * 50)

    generator = TestGenerator()

    # Test scenario grouping
    scenarios = [
        {"name": "User Login", "description": "Test login"},
        {"name": "Form Submission", "description": "Test form"},
        {"name": "Navigation Test", "description": "Test nav"},
        {"name": "API Test", "description": "Test API"},
    ]

    grouped = generator._group_scenarios_by_functionality(scenarios)
    print(f"📊 Scenario grouping:")
    for group, items in grouped.items():
        print(f"  - {group}: {len(items)} items")

    # Test endpoint grouping
    endpoints = [
        {"url": "/api/auth/login", "method": "POST"},
        {"url": "/api/users", "method": "GET"},
        {"url": "/api/data", "method": "POST"},
        {"url": "/api/info", "method": "GET"},
    ]

    grouped_endpoints = generator._group_endpoints_by_functionality(endpoints)
    print(f"\n📊 Endpoint grouping:")
    for group, items in grouped_endpoints.items():
        print(f"  - {group}: {len(items)} items")


def main():
    """Run all tests"""
    print("🧪 NEO Generator Service - Test Suite")
    print("=" * 60)

    test_generator()
    test_individual_components()

    print("\n" + "=" * 60)
    print("✅ All generator tests completed!")


if __name__ == "__main__":
    main()
