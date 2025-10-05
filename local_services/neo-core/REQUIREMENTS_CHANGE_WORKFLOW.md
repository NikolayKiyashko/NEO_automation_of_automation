# Requirements Change Workflow

## Overview

NEO-Core now supports **intelligent handling of requirements changes** through a comprehensive versioning and change management system. This workflow handles scenarios where new documentation, design changes, or requirement updates appear after the initial framework generation.

## 🔄 **Change Workflow Scenarios**

### **Scenario 1: New Design Documentation**
```
Initial State: Framework generated with basic requirements
New Input: UI/UX design specifications, wireframes, prototypes
Process: Analyze design changes → Update locators → Generate new tests
Result: Enhanced framework with design-driven test scenarios
```

### **Scenario 2: API Changes**
```
Initial State: Framework with existing API tests
New Input: Updated API documentation, new endpoints, changed schemas
Process: Detect API changes → Update API tests → Add new endpoint tests
Result: Updated API test suite with backward compatibility
```

### **Scenario 3: Business Requirements Evolution**
```
Initial State: Framework with current business logic tests
New Input: Updated business rules, new compliance requirements
Process: Analyze rule changes → Update validation logic → Add compliance tests
Result: Framework aligned with new business requirements
```

### **Scenario 4: Integration with Existing Framework**
```
Initial State: Legacy framework exists
New Input: New requirements + existing framework path
Process: Analyze existing tests → Compare with new requirements → Merge/update
Result: Enhanced existing framework with new capabilities
```

## 📋 **Workflow Steps**

### **Step 1: Submit New Documentation**

```bash
curl -X POST "http://localhost:8000/process-requirements-changes" \
  -H "Content-Type: application/json" \
  -d '{
    "new_documentation": {
      "analytical_docs": {
        "business_rules": [
          "Users must verify email before checkout",
          "Payment must be processed within 30 seconds"
        ]
      },
      "design_docs": {
        "ui_components": [
          {
            "name": "checkout_button",
            "selector": "#checkout-btn-new",
            "properties": ["clickable", "disabled_state"]
          }
        ],
        "user_flows": [
          {
            "name": "express_checkout",
            "steps": ["select_items", "click_express", "auto_fill", "confirm"]
          }
        ]
      },
      "technical_docs": {
        "api_requirements": [
          {
            "endpoint": "/api/v2/checkout",
            "method": "POST",
            "new_fields": ["express_mode", "auto_fill"]
          }
        ]
      }
    },
    "change_description": "Added express checkout functionality with auto-fill",
    "existing_framework_path": "/path/to/existing/framework",
    "update_mode": "incremental"
  }'
```

### **Step 2: Change Analysis**

The system automatically:

1. **Version Management**: Creates new documentation version with timestamp
2. **Change Detection**: Compares with previous version
3. **Impact Analysis**: Determines affected tests and components
4. **Strategy Selection**: Chooses appropriate update approach

```json
{
  "versioning_info": {
    "new_version": "v1704067200",
    "changes_count": 5,
    "change_impact": {
      "total_changes": 5,
      "breaking_changes": 0,
      "affected_tests": ["test_checkout_flow"],
      "new_tests_needed": ["test_express_checkout"],
      "deprecated_tests": [],
      "migration_required": false,
      "estimated_effort": "Средние"
    },
    "update_mode": "incremental",
    "change_description": "Added express checkout functionality"
  }
}
```

### **Step 3: Update Strategy Selection**

#### **Incremental Update** (Default)
- ✅ **Best for**: Small to medium changes
- ✅ **Speed**: Fast processing
- ✅ **Risk**: Low
- ✅ **Use case**: New features, minor UI changes, additional test cases

```json
{
  "status": "success",
  "update_type": "incremental",
  "changes_applied": [
    "Добавлено: New UI component: checkout_button",
    "Добавлено: New user flow: express_checkout",
    "Изменено: Updated API endpoint: /api/v2/checkout"
  ],
  "tests_to_add": [
    {
      "requirement_id": "ui_component_checkout_button",
      "description": "Added new UI component: checkout_button",
      "impact_level": "medium"
    }
  ],
  "tests_to_update": [
    {
      "requirement_id": "api_requirement_checkout_v2",
      "old_value": "old_checkout_endpoint",
      "new_value": "new_checkout_with_express",
      "impact_level": "medium"
    }
  ],
  "warnings": []
}
```

#### **Full Regeneration**
- ⚠️ **Best for**: Major architectural changes
- ⚠️ **Speed**: Slower processing
- ⚠️ **Risk**: Medium (creates backup)
- ⚠️ **Use case**: Complete redesign, new technology stack

```json
{
  "status": "success",
  "update_type": "full_regeneration",
  "new_framework_generated": true,
  "backup_info": {
    "original_path": "/path/to/existing/framework",
    "backup_path": "/path/to/existing/framework_backup_v1704067200",
    "backup_timestamp": "2024-01-01T10:30:00"
  },
  "changes_summary": [
    "Complete UI redesign implemented",
    "New API architecture adopted",
    "Updated business logic requirements"
  ],
  "regeneration_reason": "Полная регенерация из-за критических изменений"
}
```

#### **Migration Only**
- 🔧 **Best for**: Existing framework updates
- 🔧 **Speed**: Medium
- 🔧 **Risk**: Low (preserves existing)
- 🔧 **Use case**: Legacy framework modernization

```json
{
  "status": "success",
  "update_type": "migration_only",
  "migration_plan": {
    "existing_tests_count": 45,
    "existing_locators_count": 120,
    "migration_steps": [
      {
        "action": "update_test",
        "requirement_id": "test_checkout_flow",
        "description": "Обновить тест: Updated checkout flow with express option",
        "priority": "high"
      }
    ],
    "compatibility_issues": [],
    "estimated_time": "2-4 часа"
  },
  "migration_required": true
}
```

## 🎯 **Change Types Supported**

### **1. Added Requirements**
```python
# New business rule
"business_rules": ["New requirement: GDPR compliance"]

# New UI component
"ui_components": [{"name": "cookie_banner", "selector": "#cookie-banner"}]

# New API endpoint
"api_requirements": [{"endpoint": "/api/gdpr/consent", "method": "POST"}]
```

### **2. Modified Requirements**
```python
# Updated business rule
"business_rules": ["Modified: User verification now required within 24 hours"]

# Changed UI component
"ui_components": [{"name": "login_button", "selector": "#login-btn-v2"}]

# Updated API
"api_requirements": [{"endpoint": "/api/v2/auth", "method": "POST"}]
```

### **3. Removed Requirements**
```python
# Deprecated feature
"deprecated_features": ["legacy_payment_method"]

# Removed UI component
"removed_components": ["old_navigation_menu"]
```

### **4. Design Changes**
```python
# New design system
"design_docs": {
    "ui_components": [
        {
            "name": "primary_button",
            "selector": ".btn-primary-new",
            "properties": ["rounded", "shadow", "hover_effect"]
        }
    ],
    "color_scheme": {
        "primary": "#007bff",
        "secondary": "#6c757d"
    },
    "typography": {
        "heading": "Inter",
        "body": "Source Sans Pro"
    }
}
```

## 🔍 **Change Detection Algorithm**

### **Document Comparison**
```python
def analyze_changes(old_version, new_version):
    changes = []
    
    # Compare document types
    for doc_type in new_version.documents:
        if doc_type in old_version.documents:
            # Document exists - check for changes
            doc_changes = compare_documents(
                old_version.documents[doc_type],
                new_version.documents[doc_type]
            )
            changes.extend(doc_changes)
        else:
            # New document type
            changes.append(create_added_change(doc_type))
    
    return changes
```

### **Impact Analysis**
```python
def analyze_impact(changes, existing_tests):
    impact = ChangeImpact()
    
    for change in changes:
        if change.type == "added":
            impact.new_tests_needed.append(change.requirement_id)
        elif change.type == "removed":
            impact.deprecated_tests.append(change.requirement_id)
        elif change.type == "modified":
            impact.affected_tests.extend(find_affected_tests(change))
    
    return impact
```

## 📊 **Change Impact Levels**

### **Low Impact**
- ✅ New optional features
- ✅ Additional test cases
- ✅ Minor UI adjustments
- ✅ Non-breaking API additions

**Example**: Adding new optional field to registration form

### **Medium Impact**
- ⚠️ Modified business rules
- ⚠️ Changed UI components
- ⚠️ Updated API responses
- ⚠️ New validation requirements

**Example**: Changing password requirements from 8 to 12 characters

### **High Impact**
- 🔴 Breaking API changes
- 🔴 Removed features
- 🔴 Changed user flows
- 🔴 Security requirement changes

**Example**: Removing support for legacy authentication method

### **Breaking Impact**
- 💥 Complete architecture change
- 💥 Technology stack migration
- 💥 Database schema changes
- 💥 Major UI redesign

**Example**: Migrating from REST to GraphQL API

## 🛠 **Implementation Examples**

### **Example 1: Adding Express Checkout**

```python
# Submit new documentation
new_docs = {
    "analytical_docs": {
        "business_rules": [
            "Express checkout available for verified users",
            "Auto-fill shipping information from profile"
        ]
    },
    "design_docs": {
        "ui_components": [
            {
                "name": "express_checkout_button",
                "selector": "#express-checkout-btn",
                "properties": ["blue", "large", "animated"]
            }
        ],
        "user_flows": [
            {
                "name": "express_checkout_flow",
                "steps": [
                    "click_express_checkout",
                    "auto_fill_shipping",
                    "confirm_payment",
                    "complete_order"
                ]
            }
        ]
    },
    "technical_docs": {
        "api_requirements": [
            {
                "endpoint": "/api/checkout/express",
                "method": "POST",
                "fields": ["user_id", "auto_fill", "express_mode"]
            }
        ]
    }
}

# Process changes
result = process_requirements_changes(
    new_documentation=new_docs,
    change_description="Added express checkout functionality",
    existing_framework_path="/existing/framework",
    update_mode="incremental"
)
```

### **Example 2: UI Redesign**

```python
# Submit design changes
design_changes = {
    "design_docs": {
        "ui_components": [
            {
                "name": "navigation_menu",
                "selector": ".nav-menu-v2",
                "properties": ["dark_theme", "collapsible", "mobile_first"]
            },
            {
                "name": "primary_button",
                "selector": ".btn-primary-v2",
                "properties": ["rounded_corners", "gradient", "hover_animation"]
            }
        ],
        "layout_changes": {
            "header_height": "80px",
            "sidebar_width": "280px",
            "content_margins": "24px"
        },
        "color_scheme": {
            "primary": "#1a1a1a",
            "secondary": "#f8f9fa",
            "accent": "#007bff"
        }
    }
}

# Process with full regeneration for major design changes
result = process_requirements_changes(
    new_documentation=design_changes,
    change_description="Complete UI redesign with dark theme",
    existing_framework_path="/existing/framework",
    update_mode="full_regeneration"
)
```

### **Example 3: API Version Update**

```python
# Submit API changes
api_changes = {
    "technical_docs": {
        "api_requirements": [
            {
                "endpoint": "/api/v2/users",
                "method": "GET",
                "new_fields": ["profile_picture", "preferences"],
                "deprecated_fields": ["legacy_id"]
            },
            {
                "endpoint": "/api/v2/auth",
                "method": "POST",
                "new_authentication": "JWT_with_refresh",
                "deprecated": "basic_auth"
            }
        ],
        "migration_notes": {
            "version_deprecation": "v1 will be deprecated in 6 months",
            "breaking_changes": ["user_id format changed"],
            "backward_compatibility": "maintained for 3 months"
        }
    }
}

# Process with migration mode
result = process_requirements_changes(
    new_documentation=api_changes,
    change_description="API v2 migration with backward compatibility",
    existing_framework_path="/existing/framework",
    update_mode="migration_only"
)
```

## 🔄 **Version History Management**

### **Version Tracking**
```python
# Get version history
version_manager = RequirementsVersionManager()
history = version_manager.get_version_history()

# Access specific version
current_version = version_manager.get_current_version()
```

### **Rollback Capability**
```python
# Rollback to previous version
def rollback_to_version(version_id):
    version = load_version(version_id)
    # Restore framework to previous state
    # Regenerate tests with old requirements
    pass
```

## 🚀 **Best Practices**

### **1. Change Documentation**
- Always provide clear `change_description`
- Include business justification
- Specify impact areas
- Document breaking changes

### **2. Update Strategy Selection**
- Use **incremental** for small changes
- Use **full_regeneration** for major overhauls
- Use **migration_only** for existing framework updates

### **3. Testing Strategy**
- Always backup existing framework
- Test changes in isolated environment
- Validate backward compatibility
- Run regression tests after updates

### **4. Team Coordination**
- Notify team about breaking changes
- Provide migration timeline
- Document new requirements
- Train team on new features

## 📈 **Monitoring and Reporting**

### **Change Metrics**
- Total changes processed
- Success/failure rates
- Processing times
- Impact analysis accuracy

### **Framework Health**
- Test coverage after changes
- Locator stability
- API compatibility
- Performance impact

## 🎯 **Conclusion**

The Requirements Change Workflow provides a robust, intelligent system for handling evolving project requirements. It ensures:

- ✅ **Zero Data Loss**: All changes are tracked and reversible
- ✅ **Intelligent Analysis**: Automatic impact assessment
- ✅ **Flexible Strategies**: Multiple update approaches
- ✅ **Comprehensive Coverage**: All requirement types supported
- ✅ **Production Ready**: Robust error handling and logging

This workflow enables teams to maintain up-to-date test frameworks that evolve with their projects while preserving existing functionality and ensuring comprehensive test coverage.
