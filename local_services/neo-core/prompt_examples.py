"""
NEO Core - AI Prompts Usage Examples
Examples of how to use the specialized AI prompts
"""

import json
from ai_analyzer import AIAnalyzer
from prompts import NEOPrompts


def example_web_app_analysis():
    """Example of web application analysis"""

    # Sample parsed data from NEO Parser
    parsed_data = {
        "basic_info": {
            "title": "E-commerce Platform",
            "domain": "shop.example.com",
            "description": "Online shopping platform",
        },
        "elements": {
            "forms": [
                {
                    "action": "/login",
                    "method": "POST",
                    "inputs": [
                        {"type": "email", "name": "email", "required": True},
                        {"type": "password", "name": "password", "required": True},
                    ],
                },
                {
                    "action": "/checkout",
                    "method": "POST",
                    "inputs": [
                        {"type": "text", "name": "card_number", "required": True},
                        {"type": "text", "name": "cvv", "required": True},
                    ],
                },
            ],
            "buttons": [
                {"text": "Login", "type": "submit"},
                {"text": "Add to Cart", "type": "button"},
                {"text": "Checkout", "type": "submit"},
            ],
        },
        "api_endpoints": [
            {"url": "/api/products", "method": "GET"},
            {"url": "/api/cart", "method": "POST"},
            {"url": "/api/orders", "method": "POST"},
        ],
    }

    business_context = {
        "industry": "E-commerce",
        "critical_flows": [
            "user_registration",
            "product_purchase",
            "payment_processing",
        ],
        "compliance_requirements": ["PCI DSS", "GDPR"],
        "peak_traffic": "10000 concurrent users during sales",
    }

    analyzer = AIAnalyzer()
    result = analyzer.analyze_web_application(parsed_data, business_context)

    print("Web Application Analysis Result:")
    print(json.dumps(result, indent=2))
    return result


def example_test_strategy():
    """Example of test strategy generation"""

    project_details = {
        "technology_stack": "React.js frontend, Node.js backend, PostgreSQL database",
        "application_type": "E-commerce Web Application",
        "team_size": "Medium (5-10)",
        "timeline": "6-9 months",
        "budget_constraints": "High",
        "parsed_data": {
            "complexity_score": 7.5,
            "api_endpoints_count": 25,
            "forms_count": 8,
            "user_roles": ["customer", "admin", "vendor"],
        },
        "requirements": {
            "performance": "2s page load time",
            "availability": "99.9% uptime",
            "security": "PCI DSS compliance",
            "scalability": "100k concurrent users",
        },
    }

    analyzer = AIAnalyzer()
    result = analyzer.generate_test_strategy(project_details)

    print("Test Strategy Result:")
    print(json.dumps(result, indent=2))
    return result


def example_framework_recommendation():
    """Example of framework recommendation"""

    project_context = {
        "technology_stack": {
            "frontend": "React.js",
            "backend": "Node.js",
            "database": "PostgreSQL",
            "deployment": "Docker + Kubernetes",
        },
        "team_skills": {
            "javascript": "expert",
            "python": "intermediate",
            "java": "beginner",
            "testing_experience": "intermediate",
        },
        "requirements": {
            "ci_cd_integration": True,
            "parallel_execution": True,
            "cross_browser_testing": True,
            "api_testing": True,
            "performance_testing": True,
        },
        "constraints": {
            "budget": "medium",
            "timeline": "3 months",
            "learning_curve": "minimal",
        },
        "application_type": "Single Page Application",
    }

    analyzer = AIAnalyzer()
    result = analyzer.recommend_frameworks(project_context)

    print("Framework Recommendations:")
    print(json.dumps(result, indent=2))
    return result


def example_security_analysis():
    """Example of security analysis"""

    security_data = {
        "security_model": {
            "authentication": "JWT tokens",
            "authorization": "Role-based access control",
            "session_management": "Stateless JWT",
            "password_policy": "8+ chars, special chars required",
        },
        "authentication": {
            "methods": ["email/password", "OAuth2", "2FA"],
            "password_hashing": "bcrypt",
            "session_timeout": "30 minutes",
            "failed_login_lockout": "5 attempts",
        },
        "data_handling": {
            "encryption_at_rest": "AES-256",
            "encryption_in_transit": "TLS 1.3",
            "pii_data": ["email", "phone", "address"],
            "payment_data": "tokenized via Stripe",
        },
        "api_endpoints": {
            "public_endpoints": ["/api/products", "/api/categories"],
            "authenticated_endpoints": ["/api/profile", "/api/orders"],
            "admin_endpoints": ["/api/admin/users", "/api/admin/reports"],
            "rate_limiting": "100 requests/minute per IP",
        },
        "compliance_requirements": {
            "standards": ["PCI DSS", "GDPR", "SOC 2"],
            "data_retention": "7 years for financial data",
            "audit_logging": "All admin actions logged",
        },
    }

    analyzer = AIAnalyzer()
    result = analyzer.analyze_security(security_data)

    print("Security Analysis Result:")
    print(json.dumps(result, indent=2))
    return result


def example_prompt_customization():
    """Example of how to customize prompts"""

    # Get existing prompt
    prompts = NEOPrompts()
    web_analysis_prompt = prompts.get_prompt("web_app_analysis")

    print("Original Prompt:")
    print(f"Name: {web_analysis_prompt.name}")
    print(f"Temperature: {web_analysis_prompt.temperature}")
    print(f"Max Tokens: {web_analysis_prompt.max_tokens}")
    print(f"System Prompt: {web_analysis_prompt.system_prompt[:200]}...")

    # Create custom prompt template
    from prompts import PromptTemplate

    custom_prompt = PromptTemplate(
        name="custom_mobile_analysis",
        system_prompt="""You are a mobile app testing expert analyzing mobile applications.
Focus on mobile-specific concerns: touch interactions, device compatibility, 
performance on different devices, offline functionality, and app store compliance.""",
        user_prompt_template="""Analyze this mobile app data:

APP DATA:
{app_data}

DEVICE REQUIREMENTS:
{device_requirements}

Provide mobile-specific testing recommendations including:
1. Device compatibility matrix
2. Touch interaction tests
3. Performance on low-end devices
4. Offline functionality tests
5. App store compliance checks""",
        temperature=0.2,
        max_tokens=2500,
    )

    print("\nCustom Mobile Analysis Prompt Created:")
    print(f"Name: {custom_prompt.name}")
    print(f"Temperature: {custom_prompt.temperature}")
    print(f"System Prompt: {custom_prompt.system_prompt[:200]}...")


def run_all_examples():
    """Run all examples"""
    print("=" * 60)
    print("NEO AI PROMPTS - USAGE EXAMPLES")
    print("=" * 60)

    try:
        print("\n1. Web Application Analysis Example:")
        print("-" * 40)
        example_web_app_analysis()

        print("\n2. Test Strategy Generation Example:")
        print("-" * 40)
        example_test_strategy()

        print("\n3. Framework Recommendation Example:")
        print("-" * 40)
        example_framework_recommendation()

        print("\n4. Security Analysis Example:")
        print("-" * 40)
        example_security_analysis()

        print("\n5. Prompt Customization Example:")
        print("-" * 40)
        example_prompt_customization()

    except Exception as e:
        print(f"Error running examples: {e}")
        print("Make sure you have OPENAI_API_KEY set in your environment")


if __name__ == "__main__":
    run_all_examples()
