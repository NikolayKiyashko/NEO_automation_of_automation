# User Requirements Preservation Algorithm

## Overview

The NEO-Core service now includes a user requirements preservation system that ensures 100% preservation of user-provided test scenarios and requirements, while intelligently enriching AI-generated scenarios when exact duplicates are found.

## Problem Solved

### Before (Without Deduplication)
```json
{
  "test_scenarios": [
    {
      "name": "Login Test",  // AI-generated
      "type": "e2e",
      "steps": [
        {"action": "navigate to login", "validation": "login form visible"},
        {"action": "enter credentials", "validation": "credentials entered"}
      ]
    },
    {
      "name": "From Documentation: Login Test",  // User duplicate!
      "type": "e2e",
      "steps": [
        {"action": "navigate to login", "validation": "login form visible"},
        {"action": "enter credentials", "validation": "credentials entered"}
      ]
    }
  ]
}
```

### After (With User Requirements Preservation)
```json
{
  "test_scenarios": [
    {
      "name": "Login Test",  // AI scenario enriched with user requirements
      "type": "e2e",
      "steps": [
        {"action": "navigate to login", "validation": "login form visible"},
        {"action": "enter credentials", "validation": "credentials entered"}
      ],
      "validation_points": [
        "Basic login validation",
        {
          "validation": "Additional user requirement validation",
          "source": "user_requirement",
          "added_timestamp": "2024-01-15T10:30:00"
        }
      ],
      "enriched_with_user_requirements": true,
      "enrichment_timestamp": "2024-01-15T10:30:00",
      "user_scenario_name": "User Login Test",
      "priority": "high"  // Upgraded from user documentation
    },
    {
      "name": "From Documentation: Custom User Flow",  // 100% preserved user scenario
      "type": "e2e",
      "steps": [
        {"action": "custom user action", "validation": "custom validation"}
      ],
      "user_requirements_preserved": true,
      "source": "user_documentation"
    }
  ]
}
```

## User Requirements Preservation Algorithm

### 1. Exact Duplicate Detection

The system uses only exact step matching to detect duplicates:

#### A. Exact Step Match (100% Identity)
```python
if self._are_steps_identical(doc_steps, existing_steps):
    return {"is_exact_duplicate": True, "index": i, "match_type": "identical_steps"}
```

#### B. Step Identity Check
```python
def _are_steps_identical(steps1, steps2):
    if len(steps1) != len(steps2):
        return False
    
    for step1, step2 in zip(steps1, steps2):
        action1 = step1.get("action", "").lower().strip()
        action2 = step2.get("action", "").lower().strip()
        validation1 = step1.get("validation", "").lower().strip()
        validation2 = step2.get("validation", "").lower().strip()
        
        if action1 != action2 or validation1 != validation2:
            return False
    
    return True
```

### 2. Similarity Calculation

The similarity algorithm analyzes:

- **Actions** (70% weight): Compares step actions
- **Validations** (30% weight): Compares validation points

```python
similarity = (
    (action_matches / total_actions) * 0.7 +
    (validation_matches / total_validations) * 0.3
)
```

### 3. Scenario Merging

When duplicates are detected, the system merges scenarios by:

#### A. Description Enhancement
```python
existing_scenario["description"] = f"{existing_desc}\n\nFrom Documentation: {new_desc}"
```

#### B. Step Deduplication
- Adds new steps that don't already exist
- Prevents duplicate actions and validations

#### C. Validation Points Integration
- Merges validation points from both scenarios
- Removes duplicates

#### D. Test Data Combination
```python
existing_test_data.update(new_test_data)
```

#### E. Priority Upgrade
- User documentation scenarios can upgrade priority
- Priority order: `low` < `medium` < `high` < `critical`

## Configuration

### Similarity Threshold
```python
if similarity >= 0.8:  # 80% similarity considered duplicate
```
- **Adjustable**: Can be modified based on requirements
- **Recommendation**: 0.8 (80%) for strict deduplication, 0.6 (60%) for more aggressive merging

### Priority Order
```python
priority_order = {"low": 1, "medium": 2, "high": 3, "critical": 4}
```

## Usage Examples

### Example 1: Exact Duplicate (100% Same Steps)
```json
// AI Generated
{
  "name": "User Registration",
  "steps": [
    {"action": "click register button", "validation": "registration form opens"},
    {"action": "fill form", "validation": "form fields populated"}
  ]
}

// User Documentation (Identical Steps)
{
  "name": "User Registration", 
  "steps": [
    {"action": "click register button", "validation": "registration form opens"},
    {"action": "fill form", "validation": "form fields populated"}
  ]
}

// Result: AI scenario enriched with user requirements
{
  "name": "User Registration",  // AI scenario keeps name
  "steps": [...],  // Same steps
  "validation_points": [
    "AI validation",
    {
      "validation": "User additional validation",
      "source": "user_requirement"
    }
  ],
  "enriched_with_user_requirements": true
}
```

### Example 2: Naming Conflict (Same Name, Different Steps)
```json
// AI Generated
{
  "name": "Login Test",
  "steps": [
    {"action": "navigate to login page", "validation": "login form displayed"},
    {"action": "enter credentials", "validation": "credentials entered"}
  ]
}

// User Documentation (Same Name, Different Steps)
{
  "name": "Login Test",
  "steps": [
    {"action": "click login button", "validation": "login button clicked"},
    {"action": "verify dashboard", "validation": "dashboard displayed"}
  ]
}

// Result: AI scenario renamed, user scenario keeps original name
{
  "test_scenarios": [
    {
      "name": "AI Generated: Login Test",  // AI scenario renamed
      "original_ai_name": "Login Test",
      "renamed_due_to_conflict": true,
      "conflict_with_user_name": "Login Test"
    },
    {
      "name": "Login Test",  // User scenario keeps original name
      "original_user_name": true,
      "user_requirements_preserved": true
    }
  ]
}
```

### Example 3: No Conflict (Different Names, Different Steps)
```json
// AI Generated
{
  "name": "User Registration",
  "steps": [
    {"action": "navigate to registration", "validation": "registration form visible"},
    {"action": "fill form", "validation": "form fields populated"}
  ]
}

// User Documentation (Different Name, Different Steps)
{
  "name": "Password Reset",
  "steps": [
    {"action": "click forgot password", "validation": "reset form opens"},
    {"action": "enter email", "validation": "email field filled"}
  ]
}

// Result: Both scenarios kept with original names
{
  "test_scenarios": [
    {
      "name": "User Registration"  // AI scenario keeps original name
    },
    {
      "name": "Password Reset",  // User scenario keeps original name
      "user_requirements_preserved": true
    }
  ]
}
```

## Deduplication Statistics

The system provides detailed statistics in the analysis metadata:

```json
{
  "analysis_metadata": {
    "deduplication_stats": {
      "total_scenarios": 50,
      "ai_generated_scenarios": 40,
      "user_documentation_scenarios": 10,
      "enriched_ai_scenarios": 2,
      "preserved_user_scenarios": 10,
      "renamed_ai_scenarios": 3,
      "original_user_names": 8,
      "user_requirements_coverage": "20.0%",
      "ai_enrichment_rate": "5.0%",
      "naming_conflicts_resolved": 3
    }
  }
}
```

### Statistics Explanation

- **total_scenarios**: Final count after processing
- **ai_generated_scenarios**: Scenarios created by AI analysis
- **user_documentation_scenarios**: Scenarios from user documentation
- **enriched_ai_scenarios**: AI scenarios enriched with user requirements
- **preserved_user_scenarios**: User scenarios preserved 100%
- **renamed_ai_scenarios**: AI scenarios renamed due to naming conflicts
- **original_user_names**: User scenarios with original names preserved
- **user_requirements_coverage**: Percentage of user requirements coverage
- **ai_enrichment_rate**: Percentage of AI scenarios that were enriched
- **naming_conflicts_resolved**: Number of naming conflicts resolved

## Benefits

### 1. **Prevents Test Redundancy**
- Eliminates duplicate test cases
- Reduces test execution time
- Improves test suite efficiency

### 2. **Enhances Test Quality**
- Combines best practices from AI and user knowledge
- Upgrades priorities based on user requirements
- Enriches scenarios with additional validation points

### 3. **Maintains Traceability**
- Tracks which scenarios were merged
- Preserves timestamp of merging
- Maintains audit trail

### 4. **Intelligent Merging**
- Semantic understanding of test steps
- Context-aware similarity detection
- Priority-based enhancement

## Advanced Features

### Custom Similarity Thresholds
```python
# Can be configured per test type
similarity_thresholds = {
    "e2e": 0.8,      # Strict for E2E tests
    "unit": 0.9,     # Very strict for unit tests
    "integration": 0.7,  # More lenient for integration
    "security": 0.85,    # Moderate for security tests
}
```

### Weighted Similarity
```python
# Customizable weights for different aspects
similarity_weights = {
    "actions": 0.7,      # 70% weight on actions
    "validations": 0.3,  # 30% weight on validations
    "data": 0.1,        # 10% weight on test data
    "locators": 0.2     # 20% weight on locators
}
```

### Merge Strategies
- **Conservative**: Only merge exact duplicates (similarity = 1.0)
- **Moderate**: Merge at 80% similarity (default)
- **Aggressive**: Merge at 60% similarity
- **Custom**: Per-scenario-type thresholds

## Monitoring and Debugging

### Log Messages
```
INFO: Объединен дубликат сценария: Login Test
INFO: Добавлен новый сценарий: Password Reset
INFO: Интегрируем пользовательскую документацию с дедупликацией
```

### Debug Information
```json
{
  "duplicate_info": {
    "is_duplicate": true,
    "index": 5,
    "similarity": 0.85,
    "merge_reason": "semantic_similarity"
  }
}
```

## Best Practices

### 1. **User Documentation Structure**
```json
{
  "test_scenarios": [
    {
      "name": "Clear, descriptive name",
      "description": "Detailed description",
      "type": "e2e",
      "priority": "high",
      "steps": [
        {
          "action": "Specific action",
          "validation": "Expected result"
        }
      ]
    }
  ]
}
```

### 2. **Naming Conventions**
- Use consistent naming patterns
- Include test type in names when relevant
- Avoid generic names like "Test 1", "Test 2"

### 3. **Similarity Threshold Tuning**
- Start with default 80% threshold
- Monitor deduplication statistics
- Adjust based on false positives/negatives

### 4. **Priority Management**
- Use appropriate priority levels
- Reserve "critical" for truly critical scenarios
- Let user documentation upgrade priorities when needed

## Troubleshooting

### Common Issues

#### 1. **False Positives (Scenarios incorrectly merged)**
- **Solution**: Increase similarity threshold
- **Check**: Review similarity calculation logs
- **Adjust**: Modify weights in similarity calculation

#### 2. **False Negatives (Duplicates not detected)**
- **Solution**: Decrease similarity threshold
- **Check**: Review naming conventions
- **Improve**: Enhance semantic analysis

#### 3. **Over-aggressive Merging**
- **Solution**: Implement test-type-specific thresholds
- **Review**: Check merge statistics
- **Refine**: Adjust similarity weights

### Debug Commands
```python
# Enable detailed logging
logger.setLevel(logging.DEBUG)

# Check similarity calculation
similarity = analyzer._calculate_scenario_similarity(steps1, steps2)
print(f"Similarity: {similarity}")

# Review deduplication stats
stats = analyzer._calculate_deduplication_stats(scenarios)
print(f"Deduplication rate: {stats['deduplication_rate']}")
```

## Future Enhancements

### 1. **Machine Learning Integration**
- Train models on test scenario patterns
- Improve similarity detection accuracy
- Adaptive threshold adjustment

### 2. **Advanced Semantic Analysis**
- Natural language processing for step descriptions
- Context-aware similarity detection
- Industry-specific terminology recognition

### 3. **Visual Similarity**
- Screenshot comparison for UI tests
- Visual regression test deduplication
- Layout-based similarity detection

### 4. **Performance Optimization**
- Caching of similarity calculations
- Parallel processing for large scenario sets
- Incremental deduplication for updates

## Conclusion

The scenario deduplication algorithm ensures that the NEO-Core service produces clean, efficient test suites by intelligently merging duplicate scenarios while preserving the best aspects of both AI-generated and user-provided test cases. This results in higher quality test coverage with reduced redundancy and improved maintainability.
