import json
import os
from datetime import datetime

def create_comprehensive_test_scenarios():
    """Создает комплексные тестовые сценарии на основе требований и анализа"""

    # Загружаем результаты анализа
    with open('nkiyashko_analysis_result.json', 'r', encoding='utf-8') as f:
        analysis_data = json.load(f)

    # Загружаем пользовательские требования
    with open('prod_req/requirements_nkiyashko.md', 'r', encoding='utf-8') as f:
        requirements_text = f.read()

    # Создаем комплексные тестовые сценарии
    test_scenarios = {
        "project_info": {
            "name": "nkiyashko.ru Test Suite",
            "version": "1.0.0",
            "created_date": datetime.now().isoformat(),
            "description": "Comprehensive test suite for nkiyashko.ru based on user requirements and automated analysis"
        },
        "test_categories": {
            "smoke_tests": [],
            "functional_tests": [],
            "ui_tests": [],
            "api_tests": [],
            "security_tests": [],
            "performance_tests": [],
            "accessibility_tests": [],
            "mobile_tests": []
        },
        "test_data": {
            "valid_users": [
                {"name": "Иван Петров", "email": "ivan@example.com", "telegram": "@ivan_petrov"},
                {"name": "Анна Смирнова", "email": "anna@test.ru", "telegram": "@anna_smirnova"},
                {"name": "Тест Тестов", "email": "test@domain.com", "telegram": "@test_user"}
            ],
            "invalid_users": [
                {"name": "", "email": "invalid-email", "telegram": ""},
                {"name": "   ", "email": "@domain.com", "telegram": "invalid"},
                {"name": "Test", "email": "user@", "telegram": ""}
            ],
            "xss_payloads": [
                "<script>alert('XSS')</script>",
                "<img src=x onerror=alert('XSS')>",
                "javascript:alert('XSS')",
                "<iframe src=javascript:alert('XSS')></iframe>"
            ]
        },
        "locators": {
            "forms": {
                "offer_form": "#offer-form",
                "telegram_id_input": "#telegram_id",
                "comment_textarea": "#comment",
                "summa_range": "#summa",
                "submit_button": "button[type='submit']"
            },
            "navigation": {
                "main_menu": ".nav-menu",
                "about_section": "#about",
                "experience_section": "#experience",
                "skills_section": "#skills",
                "education_section": "#education",
                "contact_section": "#contact"
            },
            "content": {
                "candidate_name": "h1",
                "candidate_title": ".candidate-title",
                "contact_info": ".contact-info",
                "footer": "footer"
            }
        },
        "api_endpoints": analysis_data.get('api_endpoints', []),
        "performance_metrics": {
            "page_load_time": "< 3 seconds",
            "mobile_load_time": "< 5 seconds",
            "lighthouse_score": "> 90",
            "first_contentful_paint": "< 1.5 seconds",
            "largest_contentful_paint": "< 2.5 seconds"
        }
    }

    # Создаем тестовые сценарии на основе требований
    create_smoke_tests(test_scenarios)
    create_functional_tests(test_scenarios)
    create_ui_tests(test_scenarios, analysis_data)
    create_api_tests(test_scenarios, analysis_data)
    create_security_tests(test_scenarios)
    create_performance_tests(test_scenarios)
    create_accessibility_tests(test_scenarios)
    create_mobile_tests(test_scenarios)

    return test_scenarios

def create_smoke_tests(scenarios):
    """Создает smoke тесты"""
    scenarios["test_categories"]["smoke_tests"] = [
        {
            "id": "SMOKE_001",
            "name": "Site Load Test",
            "description": "Verify that the main page loads successfully",
            "priority": "Critical",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Verify page loads without errors",
                "Verify page title is present",
                "Verify main content is visible"
            ],
            "expected_results": [
                "Page loads successfully (HTTP 200)",
                "No JavaScript errors in console",
                "Page title contains 'Николай Кияшко' or similar",
                "Main content area is visible"
            ],
            "locators": ["h1", ".main-content", "title"]
        },
        {
            "id": "SMOKE_002",
            "name": "Form Visibility Test",
            "description": "Verify that the contact form is visible and accessible",
            "priority": "High",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Scroll to contact form section",
                "Verify form is visible",
                "Verify all form fields are present"
            ],
            "expected_results": [
                "Form #offer-form is visible",
                "All required fields are present",
                "Submit button is clickable"
            ],
            "locators": ["#offer-form", "#telegram_id", "#comment", "#summa"]
        }
    ]

def create_functional_tests(scenarios):
    """Создает функциональные тесты"""
    scenarios["test_categories"]["functional_tests"] = [
        {
            "id": "FUNC_001",
            "name": "Form Submission with Valid Data",
            "description": "Test form submission with valid user data",
            "priority": "Critical",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Fill telegram_id field with '@test_user'",
                "Fill comment field with 'Test message'",
                "Set summa range to 500000",
                "Click submit button",
                "Verify success message or redirect"
            ],
            "expected_results": [
                "Form submits successfully",
                "Success message is displayed",
                "Form data is sent to backend"
            ],
            "test_data": scenarios["test_data"]["valid_users"][0]
        },
        {
            "id": "FUNC_002",
            "name": "Form Validation - Empty Fields",
            "description": "Test form validation with empty required fields",
            "priority": "High",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Leave all fields empty",
                "Click submit button",
                "Verify validation errors are shown"
            ],
            "expected_results": [
                "Validation errors are displayed",
                "Form is not submitted",
                "Error messages are clear and helpful"
            ]
        },
        {
            "id": "FUNC_003",
            "name": "Form Validation - Invalid Email",
            "description": "Test form validation with invalid email format",
            "priority": "High",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Fill telegram_id with 'invalid-email'",
                "Fill comment with 'Test message'",
                "Click submit button",
                "Verify email validation error"
            ],
            "expected_results": [
                "Email validation error is shown",
                "Form is not submitted",
                "Error message indicates invalid email format"
            ]
        }
    ]

def create_ui_tests(scenarios, analysis_data):
    """Создает UI тесты"""
    scenarios["test_categories"]["ui_tests"] = [
        {
            "id": "UI_001",
            "name": "Navigation Menu Test",
            "description": "Test navigation menu functionality",
            "priority": "High",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Click on 'О себе' menu item",
                "Verify smooth scroll to about section",
                "Click on 'Опыт работы' menu item",
                "Verify smooth scroll to experience section"
            ],
            "expected_results": [
                "Smooth scrolling works correctly",
                "Active menu item is highlighted",
                "All sections are accessible"
            ],
            "locators": [".nav-menu a", "#about", "#experience"]
        },
        {
            "id": "UI_002",
            "name": "Form Field Interaction Test",
            "description": "Test form field interactions and validation",
            "priority": "Medium",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Click on telegram_id input field",
                "Type '@test_user'",
                "Click on comment textarea",
                "Type 'Test comment'",
                "Adjust summa range slider",
                "Verify all interactions work smoothly"
            ],
            "expected_results": [
                "All form fields are interactive",
                "Input validation works in real-time",
                "Range slider updates correctly"
            ],
            "locators": ["#telegram_id", "#comment", "#summa"]
        }
    ]

def create_api_tests(scenarios, analysis_data):
    """Создает API тесты"""
    scenarios["test_categories"]["api_tests"] = [
        {
            "id": "API_001",
            "name": "Form Submission API Test",
            "description": "Test API endpoint for form submission",
            "priority": "Critical",
            "steps": [
                "Prepare valid form data",
                "Send POST request to form endpoint",
                "Verify response status and data",
                "Check for proper error handling"
            ],
            "expected_results": [
                "API returns 200 status for valid data",
                "Response contains success message",
                "Error handling works for invalid data"
            ],
            "endpoints": analysis_data.get('api_endpoints', [])
        }
    ]

def create_security_tests(scenarios):
    """Создает тесты безопасности"""
    scenarios["test_categories"]["security_tests"] = [
        {
            "id": "SEC_001",
            "name": "XSS Protection Test",
            "description": "Test protection against XSS attacks",
            "priority": "High",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Fill form fields with XSS payloads",
                "Submit form",
                "Verify XSS scripts are not executed"
            ],
            "expected_results": [
                "XSS scripts are not executed",
                "Input is properly sanitized",
                "No alert dialogs appear"
            ],
            "test_data": scenarios["test_data"]["xss_payloads"]
        },
        {
            "id": "SEC_002",
            "name": "CSRF Protection Test",
            "description": "Test CSRF protection mechanisms",
            "priority": "High",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Check for CSRF tokens in form",
                "Verify token validation",
                "Test form submission without token"
            ],
            "expected_results": [
                "CSRF tokens are present",
                "Form submission without token is rejected",
                "Proper error handling for CSRF attacks"
            ]
        }
    ]

def create_performance_tests(scenarios):
    """Создает тесты производительности"""
    scenarios["test_categories"]["performance_tests"] = [
        {
            "id": "PERF_001",
            "name": "Page Load Performance Test",
            "description": "Test page loading performance",
            "priority": "Medium",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Measure page load time",
                "Check Lighthouse metrics",
                "Verify performance thresholds"
            ],
            "expected_results": [
                "Page loads in less than 3 seconds",
                "Lighthouse performance score > 90",
                "First Contentful Paint < 1.5s",
                "Largest Contentful Paint < 2.5s"
            ],
            "metrics": scenarios["performance_metrics"]
        }
    ]

def create_accessibility_tests(scenarios):
    """Создает тесты доступности"""
    scenarios["test_categories"]["accessibility_tests"] = [
        {
            "id": "A11Y_001",
            "name": "Keyboard Navigation Test",
            "description": "Test keyboard navigation accessibility",
            "priority": "Medium",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Use Tab key to navigate through elements",
                "Verify all interactive elements are reachable",
                "Test form submission using keyboard only"
            ],
            "expected_results": [
                "All elements are keyboard accessible",
                "Focus indicators are visible",
                "Tab order is logical"
            ]
        },
        {
            "id": "A11Y_002",
            "name": "Screen Reader Compatibility Test",
            "description": "Test compatibility with screen readers",
            "priority": "Medium",
            "steps": [
                "Navigate to https://nkiyashko.ru",
                "Check for proper ARIA labels",
                "Verify alt text for images",
                "Test form labels and descriptions"
            ],
            "expected_results": [
                "Proper ARIA labels are present",
                "Images have alt text",
                "Form fields have proper labels"
            ]
        }
    ]

def create_mobile_tests(scenarios):
    """Создает мобильные тесты"""
    scenarios["test_categories"]["mobile_tests"] = [
        {
            "id": "MOBILE_001",
            "name": "Mobile Responsiveness Test",
            "description": "Test mobile responsiveness",
            "priority": "High",
            "steps": [
                "Set viewport to 375x667 (iPhone SE)",
                "Navigate to https://nkiyashko.ru",
                "Verify all elements are visible and accessible",
                "Test form interaction on mobile"
            ],
            "expected_results": [
                "All content is visible on mobile",
                "Text is readable without zooming",
                "Form is usable on mobile",
                "Navigation works on touch devices"
            ],
            "viewport": "375x667"
        },
        {
            "id": "MOBILE_002",
            "name": "Tablet Responsiveness Test",
            "description": "Test tablet responsiveness",
            "priority": "Medium",
            "steps": [
                "Set viewport to 768x1024 (iPad)",
                "Navigate to https://nkiyashko.ru",
                "Verify layout adapts to tablet size",
                "Test touch interactions"
            ],
            "expected_results": [
                "Layout adapts to tablet size",
                "Touch interactions work properly",
                "Content is well-organized"
            ],
            "viewport": "768x1024"
        }
    ]

if __name__ == "__main__":
    print("Создаем комплексные тестовые сценарии...")
    scenarios = create_comprehensive_test_scenarios()

    # Сохраняем сценарии
    with open('nkiyashko_test_scenarios.json', 'w', encoding='utf-8') as f:
        json.dump(scenarios, f, indent=2, ensure_ascii=False)

    print("Тестовые сценарии созданы и сохранены в nkiyashko_test_scenarios.json")

    # Выводим статистику
    total_tests = sum(len(category) for category in scenarios["test_categories"].values())
    print(f"\nСтатистика:")
    print(f"Всего тестов: {total_tests}")
    for category, tests in scenarios["test_categories"].items():
        print(f"  {category}: {len(tests)} тестов")
