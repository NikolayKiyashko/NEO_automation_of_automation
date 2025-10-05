# Requirements Processing Guide

## Overview

NEO-Core now supports **specialized processing** of different types of requirements from various stakeholders. Each type of requirement is processed differently and integrated into appropriate validation rules.

## Supported Requirement Types

### 1. **Analytical Requirements** (`analytical_docs`)
**Source**: Business Analysts, Product Owners  
**Priority**: High  
**Focus**: Business logic, user workflows, compliance

### 2. **Technical Requirements** (`technical_docs`)
**Source**: Technical Architects, Developers  
**Priority**: Medium  
**Focus**: API specifications, performance, security

### 3. **Testing Requirements** (`test_docs`)
**Source**: QA Engineers, Test Managers  
**Priority**: High  
**Focus**: Test coverage, quality gates, testing standards

## Input Data Structure

```json
{
  "user_documentation": {
    "analytical_docs": {
      "business_rules": [
        "Users must authenticate before accessing payment features",
        "Payment validation requires valid credit card information",
        "Order total must be calculated before checkout"
      ],
      "compliance_requirements": [
        "GDPR compliance for user data",
        "PCI DSS for payment processing"
      ],
      "category": "e-commerce"
    },
    "technical_docs": {
      "api_requirements": [
        "REST API must return 200 for successful requests",
        "API response time must be under 500ms",
        "All API endpoints must have authentication"
      ],
      "performance_requirements": [
        "Page load time must be under 2 seconds",
        "Database queries must complete within 100ms"
      ],
      "security_requirements": [
        "HTTPS must be enforced for all communications",
        "SQL injection protection must be implemented"
      ]
    },
    "test_docs": {
      "coverage_requirements": [
        "Code coverage must be at least 80%",
        "Critical user flows must have 100% test coverage"
      ],
      "quality_gates": {
        "test_pass_rate": "95%",
        "performance_threshold": "2s",
        "security_scan": "required"
      }
    }
  }
}
```

## Processing Logic

### Analytical Requirements Processing
```python
def _process_analytical_docs(self, user_documentation, validation_rules):
    """
    - Business rules → analyst_requirements (high priority)
    - Compliance requirements → compliance_requirements
    - Category-based organization
    """
```

### Technical Requirements Processing
```python
def _process_technical_docs(self, user_documentation, validation_rules):
    """
    - API requirements → technical_requirements
    - Performance requirements → performance_requirements
    - Security requirements → security_requirements
    """
```

### Testing Requirements Processing
```python
def _process_test_docs(self, user_documentation, validation_rules):
    """
    - Coverage requirements → testing_requirements
    - Quality gates → testing_requirements (quality_gate type)
    - Test scenarios → handled separately in main logic
    """
```

## Output Structure

```json
{
  "validation_rules": {
    "form_validation": [...],
    "business_rules": [...],
    "technical_requirements": [
      {
        "requirement": "REST API must return 200 for successful requests",
        "source": "technical_docs",
        "type": "technical_requirement",
        "priority": "medium"
      }
    ],
    "analyst_requirements": [
      {
        "requirement": "Users must authenticate before accessing payment features",
        "source": "analytical_docs",
        "type": "business_requirement",
        "priority": "high"
      }
    ],
    "testing_requirements": [
      {
        "requirement": "Code coverage must be at least 80%",
        "source": "test_docs",
        "type": "testing_requirement",
        "priority": "high"
      },
      {
        "requirement": {
          "test_pass_rate": "95%",
          "performance_threshold": "2s"
        },
        "source": "test_docs",
        "type": "quality_gate",
        "category": "testing_standards"
      }
    ],
    "security_requirements": [...],
    "compliance_requirements": [
      "GDPR compliance for user data",
      "PCI DSS for payment processing"
    ],
    "performance_requirements": [
      "Page load time must be under 2 seconds"
    ]
  }
}
```

## Key Differences in Processing

### 1. **Priority Assignment**
- **Analytical**: High priority (business critical)
- **Technical**: Medium priority (implementation critical)
- **Testing**: High priority (quality critical)

### 2. **Categorization**
- **Analytical**: Business rules, compliance
- **Technical**: API, performance, security
- **Testing**: Coverage, quality gates

### 3. **Integration Strategy**
- **Analytical**: Direct business rule integration
- **Technical**: Specialized technical validation
- **Testing**: Quality assurance integration

## Usage Examples

### Example 1: E-commerce Application
```json
{
  "analytical_docs": {
    "business_rules": [
      "Shopping cart must persist across sessions",
      "Payment must be processed within 30 seconds"
    ]
  },
  "technical_docs": {
    "api_requirements": [
      "Payment API must use HTTPS",
      "API rate limiting: 100 requests/minute"
    ]
  },
  "test_docs": {
    "coverage_requirements": [
      "Payment flow must have 100% test coverage"
    ]
  }
}
```

### Example 2: Banking Application
```json
{
  "analytical_docs": {
    "business_rules": [
      "Transaction limits must be enforced",
      "Audit trail must be maintained"
    ],
    "compliance_requirements": [
      "SOX compliance required",
      "PCI DSS Level 1 certification"
    ]
  },
  "technical_docs": {
    "security_requirements": [
      "Multi-factor authentication required",
      "Encryption at rest and in transit"
    ]
  },
  "test_docs": {
    "quality_gates": {
      "security_scan": "required",
      "penetration_test": "required"
    }
  }
}
```

## Benefits

### 1. **Stakeholder-Specific Processing**
- Each stakeholder's requirements are handled appropriately
- Priority and categorization based on source

### 2. **Comprehensive Validation**
- All requirement types integrated into validation rules
- Specialized processing for different domains

### 3. **Traceability**
- Source tracking for each requirement
- Type and priority metadata

### 4. **Flexibility**
- Support for structured and unstructured requirements
- Multiple input formats (string, list, dict)

## Migration from Legacy

### Before (All requirements mixed):
```json
{
  "user_documentation": {
    "requirements": [
      "Business rule 1",
      "Technical requirement 1", 
      "Test requirement 1"
    ]
  }
}
```

### After (Specialized processing):
```json
{
  "user_documentation": {
    "analytical_docs": ["Business rule 1"],
    "technical_docs": ["Technical requirement 1"],
    "test_docs": ["Test requirement 1"]
  }
}
```

**Legacy support maintained**: Old `requirements` field still works for backward compatibility.
