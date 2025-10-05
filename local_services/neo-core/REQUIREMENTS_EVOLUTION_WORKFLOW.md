# Requirements Evolution Workflow - Complete Entry Point

## 🎯 **Overview**

The `/requirements-evolution-workflow` endpoint is the **main entry point** for handling requirements changes in NEO-Core. It provides a complete, automated workflow that intelligently processes new requirements, determines necessary actions, and enriches existing frameworks.

## 🔄 **Complete Workflow Steps**

### **Step 1: Requirements Analysis**
```
Input: New requirements documentation
Process: Compare with previous version, analyze changes
Output: Detailed change analysis with impact assessment
```

### **Step 2: Parser Necessity Check**
```
Input: Requirements analysis + new requirements
Process: Determine if parsing is needed based on changes
Output: Boolean decision + reasoning
```

### **Step 3: Target Application Parsing** (Conditional)
```
Input: Target URL (if parser needed)
Process: Parse application using NEO-Parser service
Output: Parsed data (pages, forms, locators, interactions)
```

### **Step 4: Data Changes Analysis**
```
Input: Parsed data + previous version data
Process: Compare and identify differences
Output: Detailed data change report
```

### **Step 5: Missing Test Cases Generation**
```
Input: Requirements changes + data changes
Process: Generate new test cases based on gaps
Output: List of new test cases to be created
```

### **Step 6: Framework Backup** (Optional)
```
Input: Existing framework path + change description
Process: Create timestamped backup
Output: Backup information and location
```

### **Step 7: Framework Enrichment**
```
Input: New test cases + existing framework
Process: Add new tests, update existing ones
Output: Enriched framework with changes applied
```

## 📋 **API Usage**

### **Basic Request**
```bash
curl -X POST "http://localhost:8000/requirements-evolution-workflow" \
  -H "Content-Type: application/json" \
  -d '{
    "new_requirements": {
      "design_docs": {
        "ui_components": [
          {
            "name": "express_checkout_button",
            "selector": "#express-checkout-btn",
            "properties": ["blue", "large", "animated"]
          }
        ]
      },
      "analytical_docs": {
        "business_rules": [
          "Express checkout available for verified users",
          "Auto-fill shipping information from profile"
        ]
      }
    },
    "change_description": "Added express checkout functionality",
    "target_url": "https://example.com",
    "white_rabbit_path": "white_rabbit",
    "backup_enabled": true
  }'
```

### **Parameters**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `new_requirements` | Dict | ✅ | - | New/changed requirements documentation |
| `change_description` | String | ✅ | - | Description of changes made |
| `target_url` | String | ❌ | null | URL to parse (if parser is needed) |
| `white_rabbit_path` | String | ❌ | "white_rabbit" | Path to existing framework folder |
| `backup_enabled` | Boolean | ❌ | true | Whether to create backup before enrichment |

## 🔍 **Detailed Workflow Analysis**

### **Step 1: Requirements Analysis**

The system analyzes new requirements against the previous version:

```json
{
  "requirements_analysis": {
    "status": "success",
    "update_type": "incremental",
    "changes_applied": [
      "Добавлено: New UI component: express_checkout_button",
      "Добавлено: New business rule: Express checkout available"
    ],
    "tests_to_add": [
      {
        "requirement_id": "ui_component_express_checkout_button",
        "description": "Added new UI component: express_checkout_button",
        "impact_level": "medium"
      }
    ],
    "versioning_info": {
      "new_version": "v1704067200",
      "changes_count": 2,
      "change_impact": {
        "total_changes": 2,
        "breaking_changes": 0,
        "affected_tests": [],
        "new_tests_needed": ["ui_component_express_checkout_button"],
        "estimated_effort": "Низкие"
      }
    }
  }
}
```

### **Step 2: Parser Necessity Check**

The system intelligently determines if parsing is needed:

```python
def _determine_parser_necessity(requirements_analysis, new_requirements):
    # Check for design changes
    if new_requirements.get("design_docs"):
        return True  # Parser needed
    
    # Check for UI component changes
    ui_components = new_requirements.get("design_docs", {}).get("ui_components", [])
    if ui_components:
        return True  # Parser needed
    
    # Check for breaking changes
    breaking_changes = requirements_analysis.get("versioning_info", {}).get("change_impact", {}).get("breaking_changes", 0)
    if breaking_changes > 0:
        return True  # Parser recommended
    
    return False  # No parser needed
```

### **Step 3: Target Application Parsing**

If parser is needed, the system calls NEO-Parser service:

```json
{
  "parser_analysis": {
    "parser_needed": true,
    "target_url": "https://example.com",
    "parsed_data_available": true
  },
  "parsed_data": {
    "status": "success",
    "target_url": "https://example.com",
    "pages_found": 5,
    "forms_detected": 3,
    "interactions_identified": 12,
    "locators_extracted": 45,
    "timestamp": "2024-01-01T10:30:00"
  }
}
```

### **Step 4: Data Changes Analysis**

The system compares parsed data with previous version:

```json
{
  "data_changes": {
    "status": "analyzed",
    "new_pages": 2,
    "modified_pages": 1,
    "new_forms": 1,
    "modified_forms": 0,
    "new_locators": 15,
    "modified_locators": 3,
    "removed_locators": 1,
    "changes_summary": [
      "New checkout page detected",
      "Login form updated with new fields",
      "Navigation menu structure changed"
    ]
  }
}
```

### **Step 5: Missing Test Cases Generation**

Based on requirements and data changes, new test cases are generated:

```json
{
  "missing_tests": {
    "status": "generated",
    "new_test_cases": [
      {
        "name": "test_ui_component_express_checkout_button",
        "description": "Added new UI component: express_checkout_button",
        "type": "e2e",
        "priority": "medium",
        "source": "requirements_change",
        "generated_from": "ui_component_express_checkout_button"
      },
      {
        "name": "test_new_pages_functionality",
        "description": "Test functionality of newly detected pages",
        "type": "e2e",
        "priority": "high",
        "source": "parser_data",
        "generated_from": "new_pages"
      }
    ],
    "total_generated": 2,
    "generation_sources": {
      "requirements_based": 1,
      "parser_based": 1
    }
  }
}
```

### **Step 6: Framework Backup**

Before making changes, the system creates a backup:

```json
{
  "backup_info": {
    "status": "success",
    "backup_path": "backups/backup_20240101_103000",
    "original_path": "white_rabbit",
    "backup_timestamp": "2024-01-01T10:30:00",
    "change_description": "Added express checkout functionality",
    "files_backed_up": 156
  }
}
```

### **Step 7: Framework Enrichment**

The system enriches the existing framework:

```json
{
  "enrichment_result": {
    "status": "success",
    "framework_path": "white_rabbit",
    "backup_available": true,
    "enrichment_timestamp": "2024-01-01T10:30:00",
    "changes_applied": [
      "Added test: test_ui_component_express_checkout_button",
      "Added test: test_new_pages_functionality",
      "Updated 15 locators"
    ],
    "files_added": [
      "tests/test_ui_component_express_checkout_button.py",
      "tests/test_new_pages_functionality.py"
    ],
    "files_modified": [
      "src/locators/locators.py"
    ],
    "summary": {
      "total_changes": 3,
      "files_added": 2,
      "files_modified": 1,
      "backup_created": true
    }
  }
}
```

## 🎯 **Complete Response Example**

```json
{
  "status": "success",
  "workflow_type": "requirements_evolution",
  "timestamp": "2024-01-01T10:30:00",
  "steps_completed": [
    "requirements_analysis",
    "parser_necessity_check",
    "data_comparison",
    "missing_tests_generation",
    "framework_backup",
    "framework_enrichment"
  ],
  "requirements_analysis": { /* ... */ },
  "parser_analysis": { /* ... */ },
  "data_changes": { /* ... */ },
  "missing_tests": { /* ... */ },
  "backup_info": { /* ... */ },
  "enrichment_result": { /* ... */ },
  "summary": {
    "total_changes": 2,
    "new_tests_added": 2,
    "existing_tests_updated": 0,
    "framework_enriched": true
  }
}
```

## 🔧 **Backup Strategy**

### **Automatic Backup Creation**
- ✅ **Enabled by default** (`backup_enabled: true`)
- ✅ **Timestamped folders**: `backups/backup_20240101_103000/`
- ✅ **Complete framework copy**: All files and directories
- ✅ **Metadata included**: Change description, timestamp, file count

### **Backup Structure**
```
backups/
├── backup_20240101_103000/          # First change
│   ├── src/
│   ├── tests/
│   ├── requirements.txt
│   └── ...
├── backup_20240101_150000/          # Second change
│   ├── src/
│   ├── tests/
│   └── ...
└── backup_20240102_090000/          # Third change
    ├── src/
    ├── tests/
    └── ...
```

### **Backup Information**
```json
{
  "backup_path": "backups/backup_20240101_103000",
  "original_path": "white_rabbit",
  "backup_timestamp": "2024-01-01T10:30:00",
  "change_description": "Added express checkout functionality",
  "files_backed_up": 156
}
```

## 🚀 **Use Cases**

### **Use Case 1: Adding New Features**
```bash
# New feature: Express checkout
curl -X POST "http://localhost:8000/requirements-evolution-workflow" \
  -d '{
    "new_requirements": {
      "design_docs": {
        "ui_components": [{"name": "express_checkout_btn", "selector": "#express-btn"}]
      }
    },
    "change_description": "Added express checkout feature",
    "target_url": "https://shop.example.com"
  }'
```

### **Use Case 2: UI Redesign**
```bash
# Complete UI redesign
curl -X POST "http://localhost:8000/requirements-evolution-workflow" \
  -d '{
    "new_requirements": {
      "design_docs": {
        "color_scheme": {"primary": "#1a1a1a"},
        "ui_components": [{"name": "nav_menu_v2", "selector": ".nav-v2"}]
      }
    },
    "change_description": "Complete UI redesign with dark theme",
    "target_url": "https://app.example.com",
    "backup_enabled": true
  }'
```

### **Use Case 3: API Changes**
```bash
# API version update
curl -X POST "http://localhost:8000/requirements-evolution-workflow" \
  -d '{
    "new_requirements": {
      "technical_docs": {
        "api_requirements": [
          {"endpoint": "/api/v2/users", "new_fields": ["preferences"]}
        ]
      }
    },
    "change_description": "API v2 migration",
    "backup_enabled": true
  }'
```

### **Use Case 4: Business Rule Changes**
```bash
# New business rules
curl -X POST "http://localhost:8000/requirements-evolution-workflow" \
  -d '{
    "new_requirements": {
      "analytical_docs": {
        "business_rules": [
          "GDPR compliance required for EU users",
          "Two-factor authentication mandatory"
        ]
      }
    },
    "change_description": "Added GDPR compliance and 2FA requirements",
    "backup_enabled": true
  }'
```

## ⚡ **Performance Considerations**

### **Optimization Features**
- ✅ **Conditional Parsing**: Only parses when needed
- ✅ **Incremental Updates**: Only changes what's necessary
- ✅ **Smart Backup**: Only backs up when changes are made
- ✅ **Parallel Processing**: Multiple steps can run concurrently

### **Expected Performance**
- **Small Changes**: 30-60 seconds
- **Medium Changes**: 1-3 minutes
- **Large Changes**: 3-5 minutes
- **Backup Creation**: 10-30 seconds (depending on framework size)

## 🛡️ **Error Handling**

### **Graceful Degradation**
- ✅ **Parser Failure**: Continues without parsing
- ✅ **Backup Failure**: Continues with warning
- ✅ **Partial Success**: Reports what succeeded
- ✅ **Rollback Capability**: Can restore from backup

### **Error Response Example**
```json
{
  "status": "partial_success",
  "workflow_type": "requirements_evolution",
  "steps_completed": [
    "requirements_analysis",
    "parser_necessity_check",
    "framework_backup"
  ],
  "steps_failed": [
    "data_comparison",
    "missing_tests_generation"
  ],
  "error_details": {
    "parser_error": "Target URL not accessible",
    "impact": "Some test cases may be missing"
  },
  "backup_info": {
    "status": "success",
    "backup_path": "backups/backup_20240101_103000"
  }
}
```

## 📊 **Monitoring and Logging**

### **Comprehensive Logging**
- ✅ **Step-by-step progress**: Each workflow step logged
- ✅ **Performance metrics**: Timing for each step
- ✅ **Change tracking**: All modifications recorded
- ✅ **Audit trail**: Complete history of changes

### **Log Example**
```
2024-01-01 10:30:00 - Starting Requirements Evolution Workflow
2024-01-01 10:30:01 - Step 1: Analyzing requirements changes
2024-01-01 10:30:02 - Step 2: Determining if parser is needed
2024-01-01 10:30:03 - Step 3: Parsing target URL: https://example.com
2024-01-01 10:30:05 - Step 4: Comparing with previous version data
2024-01-01 10:30:06 - Step 5: Generating missing test cases
2024-01-01 10:30:07 - Step 6: Creating backup of existing framework
2024-01-01 10:30:10 - Step 7: Enriching existing framework
2024-01-01 10:30:12 - Requirements Evolution Workflow completed successfully
```

## 🎯 **Conclusion**

The Requirements Evolution Workflow provides a **complete, intelligent, and automated solution** for handling requirements changes. It:

- ✅ **Analyzes changes intelligently**
- ✅ **Determines necessary actions automatically**
- ✅ **Parses applications when needed**
- ✅ **Generates missing test cases**
- ✅ **Creates backups for safety**
- ✅ **Enriches existing frameworks**
- ✅ **Provides comprehensive reporting**

This workflow ensures that your test frameworks evolve seamlessly with your requirements while maintaining data integrity and providing full traceability of all changes.
