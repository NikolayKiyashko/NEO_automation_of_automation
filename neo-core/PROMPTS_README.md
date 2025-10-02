# NEO Core - AI Prompts System

## Overview

The NEO Core AI Prompts System provides specialized, expert-level prompts for different types of testing analysis. Each prompt is designed by domain experts to extract maximum value from AI analysis.

## Available Prompts

### 1. Web Application Analysis (`web_app_analysis`)
**Purpose**: Comprehensive analysis of web applications for testing strategy
**Expert Level**: Senior Test Automation Engineer
**Focus Areas**:
- Critical user flows and business logic
- Security vulnerabilities and edge cases
- Performance bottlenecks and scalability
- Cross-browser compatibility
- Accessibility compliance
- API integration points

**Usage**:
```python
analyzer = AIAnalyzer()
result = analyzer.analyze_web_application(parsed_data, business_context)
```

### 2. Test Strategy Planning (`test_strategy`)
**Purpose**: Design comprehensive test strategies
**Expert Level**: Senior QA Architect
**Focus Areas**:
- Risk-based testing approach
- Test pyramid principles
- CI/CD integration requirements
- Resource optimization
- ROI analysis

**Usage**:
```python
result = analyzer.generate_test_strategy(project_details)
```

### 3. Business Rules Extraction (`business_rules`)
**Purpose**: Extract testable business rules from application data
**Expert Level**: Business Analyst + QA Expert
**Focus Areas**:
- Validation rules and constraints
- Workflow dependencies
- User permission matrices
- Data transformation rules
- Compliance requirements

### 4. Test Scenario Generation (`test_scenarios`)
**Purpose**: Create comprehensive test scenarios
**Expert Level**: Expert Test Case Designer
**Focus Areas**:
- Boundary value analysis
- Equivalence partitioning
- State transition testing
- Error handling scenarios
- Security attack vectors

### 5. Framework Selection (`framework_selection`)
**Purpose**: Recommend optimal testing frameworks
**Expert Level**: Technical Architect
**Focus Areas**:
- Technical compatibility
- Team expertise requirements
- Maintenance overhead
- Community support
- Integration capabilities

### 6. Code Quality Analysis (`code_quality`)
**Purpose**: Analyze code quality and testability
**Expert Level**: Code Quality Expert
**Focus Areas**:
- Code complexity and maintainability
- Testability assessment
- Architectural concerns
- Security vulnerabilities
- Performance bottlenecks

### 7. Performance Analysis (`performance_analysis`)
**Purpose**: Performance testing strategy design
**Expert Level**: Performance Engineering Expert
**Focus Areas**:
- Load patterns and user behavior
- Resource utilization
- Scalability planning
- Optimization opportunities

### 8. Security Analysis (`security_analysis`)
**Purpose**: Security testing requirements analysis
**Expert Level**: Cybersecurity Expert
**Focus Areas**:
- Authentication and authorization flaws
- Input validation vulnerabilities
- Data protection concerns
- Compliance requirements

## API Endpoints

### Core Service Endpoints
- `POST /analyze-web-app` - Web application analysis
- `POST /generate-test-strategy` - Test strategy generation
- `POST /recommend-frameworks` - Framework recommendations
- `POST /analyze-security` - Security analysis
- `GET /analysis-types` - List available analysis types

### Request Examples

#### Web Application Analysis
```json
{
  "parsed_data": {
    "basic_info": {"title": "E-commerce Platform"},
    "elements": {"forms": [...], "buttons": [...]},
    "api_endpoints": [...]
  },
  "business_context": {
    "industry": "E-commerce",
    "critical_flows": ["user_registration", "payment"],
    "compliance_requirements": ["PCI DSS", "GDPR"]
  }
}
```

#### Test Strategy Generation
```json
{
  "technology_stack": "React.js, Node.js, PostgreSQL",
  "application_type": "E-commerce Web Application",
  "team_size": "Medium (5-10)",
  "timeline": "6-9 months",
  "budget_constraints": "High",
  "requirements": {
    "performance": "2s page load time",
    "availability": "99.9% uptime"
  }
}
```

## Prompt Configuration

### Temperature Settings
- **Low (0.1)**: Consistent, factual analysis (business rules, security)
- **Medium (0.2)**: Balanced creativity and consistency (strategy, frameworks)
- **Higher (0.3)**: More creative scenarios (test scenarios)

### Token Limits
- **Standard (2000-2500)**: Most analysis types
- **Extended (3000-4000)**: Complex strategy and scenario generation

### Quality Gates
```python
QUALITY_GATES = {
    "min_test_coverage": 80,
    "max_complexity_score": 10,
    "max_response_time_ms": 2000,
    "min_security_score": 8,
    "max_technical_debt_ratio": 0.05
}
```

## Customization

### Creating Custom Prompts
```python
from prompts import PromptTemplate

custom_prompt = PromptTemplate(
    name="mobile_app_analysis",
    system_prompt="You are a mobile testing expert...",
    user_prompt_template="Analyze this mobile app: {app_data}",
    temperature=0.2,
    max_tokens=2500
)
```

### Framework Compatibility Matrix
```python
FRAMEWORK_COMPATIBILITY = {
    "javascript": {
        "unit": ["jest", "mocha", "jasmine"],
        "e2e": ["playwright", "cypress", "selenium"],
        "api": ["supertest", "newman", "postman"]
    },
    "python": {
        "unit": ["pytest", "unittest", "nose2"],
        "e2e": ["selenium", "playwright-python"],
        "api": ["requests", "httpx", "tavern"]
    }
}
```

## Best Practices

### 1. Context Preparation
- Provide rich, structured data to prompts
- Include business context when available
- Use consistent data formats

### 2. Result Validation
- Always validate AI results against quality gates
- Check for required fields and logical consistency
- Review recommendations for feasibility

### 3. Prompt Selection
- Choose the most specific prompt for your use case
- Combine multiple prompts for comprehensive analysis
- Consider the expertise level of each prompt

### 4. Error Handling
- Handle API timeouts gracefully
- Provide fallback responses
- Log errors for debugging

## Integration Examples

### With NEO Parser
```python
# Parse web application
parser_result = web_parser.parse_web_application(url)

# Analyze with AI
analyzer = AIAnalyzer()
analysis = analyzer.analyze_web_application(
    parser_result["data"],
    {"industry": "fintech", "compliance": ["SOX", "PCI"]}
)
```

### With NEO Generator
```python
# Get framework recommendations
frameworks = analyzer.recommend_frameworks(project_context)

# Use recommendations in generator
generator.generate_tests(
    framework=frameworks["recommendations"]["unit_testing"]["framework"],
    test_data=analysis_data
)
```

## Monitoring and Analytics

### Success Metrics
- Analysis completion rate
- Recommendation accuracy
- User satisfaction scores
- Time to generate results

### Quality Metrics
- Prompt response consistency
- Result validation pass rate
- Business rule extraction accuracy
- Framework recommendation relevance

## Troubleshooting

### Common Issues
1. **API Key Missing**: Set `OPENAI_API_KEY` environment variable
2. **Token Limit Exceeded**: Reduce input data size or increase max_tokens
3. **Invalid JSON Response**: AI returned text instead of JSON (handled automatically)
4. **Context Too Large**: Split large contexts into smaller chunks

### Debug Mode
```python
# Enable detailed logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Run analysis with debug info
result = analyzer.analyze_web_application(data, context)
print(f"Prompt used: {result.get('prompt_used')}")
print(f"Tokens consumed: {result.get('token_usage')}")
```

## Future Enhancements

### Planned Features
- Custom prompt templates via API
- Prompt performance analytics
- Multi-language prompt support
- Industry-specific prompt variants
- Prompt A/B testing framework

### Integration Roadmap
- Integration with more AI models (Claude, Gemini)
- Real-time prompt optimization
- Collaborative prompt development
- Prompt marketplace for sharing

---

The NEO Prompts System transforms generic AI capabilities into specialized testing expertise, providing professional-grade analysis across all aspects of software testing.
