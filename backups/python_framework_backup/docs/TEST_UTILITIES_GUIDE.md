# NEO Framework Test Utilities Guide

## Overview

The NEO Framework includes comprehensive test utilities designed to make test writing more readable, maintainable, and efficient. These utilities follow modern testing patterns and provide high-level abstractions for common testing scenarios.

## Key Benefits

- **🚀 Reduced Code Complexity**: Up to 60% less boilerplate code
- **📖 Improved Readability**: Clear, self-documenting test structure
- **🔧 Easy Maintenance**: Centralized test object creation and management
- **🎯 Better Coverage**: Standardized patterns for comprehensive testing
- **⚡ Faster Development**: Reusable components and decorators

## Core Components

### 1. Builder Pattern Classes

#### WebElementBuilder
Creates web elements with fluent interface:

```python
from utils.test_utilities import WebElementBuilder

# Create an email input field
email_input = (WebElementBuilder("email")
               .with_name("email")
               .with_placeholder("Enter email")
               .required()
               .build())

# Create a submit button
submit_button = (WebElementBuilder("submit")
                 .with_type("submit")
                 .with_attribute("value", "Submit")
                 .build())
```

#### FormBuilder
Creates complete forms with multiple elements:

```python
from utils.test_utilities import FormBuilder, WebElementBuilder

login_form = (FormBuilder("login_form")
              .with_action("/login")
              .with_method("POST")
              .with_id("login-form")
              .add_input(WebElementBuilder("email").with_name("email").required())
              .add_input(WebElementBuilder("password").with_name("password").required())
              .add_button(WebElementBuilder("submit").with_attribute("value", "Login"))
              .build())
```

#### WebDriverBuilder
Creates mock WebDriver objects for testing:

```python
from utils.test_utilities import WebDriverBuilder, FormBuilder

driver = (WebDriverBuilder()
          .with_title("Login Page")
          .with_url("https://example.com/login")
          .add_form(FormBuilder("login").with_action("/login").build())
          .build())
```

#### TestDataBuilder
Creates structured test data:

```python
from utils.test_utilities import TestDataBuilder

user_data = (TestDataBuilder("user")
             .email_field("email", "user@example.com")
             .password_field("password", "password123")
             .with_field("name", "Test User", required=True)
             .with_field("age", 25, required=True)
             .build())
```

### 2. Factory Pattern Classes

#### WebElementFactory
Pre-built common web elements:

```python
from utils.test_utilities import WebElementFactory

# Common elements
email_input = WebElementFactory.create_email_input("email")
password_input = WebElementFactory.create_password_input("password")
submit_button = WebElementFactory.create_submit_button("Login")
text_input = WebElementFactory.create_text_input("username", "Enter username")
```

#### FormFactory
Pre-built common forms:

```python
from utils.test_utilities import FormFactory

# Common forms
login_form = FormFactory.create_login_form()
registration_form = FormFactory.create_registration_form()
contact_form = FormFactory.create_contact_form()
```

#### WebDriverFactory
Pre-built common page scenarios:

```python
from utils.test_utilities import WebDriverFactory

# Common page types
login_page = WebDriverFactory.create_login_page()
registration_page = WebDriverFactory.create_registration_page()
contact_page = WebDriverFactory.create_contact_page()
complex_page = WebDriverFactory.create_complex_page()
```

#### TestDataFactory
Pre-built common test data:

```python
from utils.test_utilities import TestDataFactory

# Common data types
user_data = TestDataFactory.create_user_data()
admin_data = TestDataFactory.create_admin_data()
invalid_data = TestDataFactory.create_invalid_data()
minimal_data = TestDataFactory.create_minimal_data()
```

### 3. Helper Classes

#### TestAssertions
Custom assertion methods:

```python
from utils.test_utilities import TestAssertions

# Page assertions
TestAssertions.assert_page_loaded(driver, "Expected Title")
TestAssertions.assert_form_present(driver, "form-id")

# Element assertions
TestAssertions.assert_element_visible(element)
TestAssertions.assert_element_enabled(element)

# Validation assertions
TestAssertions.assert_validation_success(result)
TestAssertions.assert_validation_failure(result, ["error1", "error2"])
```

#### MockManager
Manages complex mocking scenarios:

```python
from utils.test_utilities import MockManager

mock_service = Mock()
mock_manager = MockManager(mock_service)

with mock_manager.patch_method("process", return_value=Mock(success=True)).patch_method("validate", return_value=Mock(is_valid=True)):
    # Your test code here
    result = mock_service.process("test_data")
    assert result.success is True
```

#### TestContext
Context manager for complex test setup:

```python
from utils.test_utilities import TestContext, TestDataFactory

def setup_context(ctx):
    ctx.add_data("driver", WebDriverFactory.create_login_page())
    ctx.add_data("user_data", TestDataFactory.create_user_data())
    ctx.add_data("admin_data", TestDataFactory.create_admin_data())

with TestContext(setup_func=setup_context) as ctx:
    driver = ctx.get_data("driver")
    user_data = ctx.get_data("user_data")
    # Your test code here
```

### 4. Decorators

#### @with_mock_driver
Automatically sets up mock drivers:

```python
from utils.test_utilities import with_mock_driver

@with_mock_driver("login")
def test_login_page(driver):
    # driver is automatically set up as a login page
    TestAssertions.assert_page_loaded(driver)
```

#### @with_test_data
Automatically sets up test data:

```python
from utils.test_utilities import with_test_data

@with_test_data("user")
def test_with_user_data(test_data):
    # test_data is automatically set up with user data
    assert test_data["fields"]["email"] == "user@example.com"
```

#### @with_mock_service
Automatically mocks services:

```python
from utils.test_utilities import with_mock_service

@with_mock_service("auth")
def test_with_auth_service(auth_service):
    # auth_service is automatically mocked
    result = auth_service.authenticate("user", "pass")
    assert result.success is True
```

### 5. Utility Functions

#### create_test_scenario
Creates standardized test scenarios:

```python
from utils.test_utilities import create_test_scenario

scenario = create_test_scenario(
    name="User registration",
    description="Test complete user registration flow",
    steps=[
        "Navigate to registration page",
        "Fill registration form",
        "Submit form",
        "Verify success message"
    ],
    expected_result="User registered successfully"
)
```

#### create_validation_test
Creates validation tests:

```python
from utils.test_utilities import create_validation_test

validation_test = create_validation_test("email", [
    {"value": "valid@example.com", "expected": True},
    {"value": "invalid-email", "expected": False},
    {"value": "", "expected": False}
])
```

#### create_performance_test
Creates performance tests:

```python
from utils.test_utilities import create_performance_test

perf_test = create_performance_test("page_load", max_duration=2.0)
```

## Usage Examples

### Simple Test with Utilities

```python
import pytest
from utils.test_utilities import (
    WebDriverFactory, TestDataFactory, TestAssertions,
    with_mock_driver, with_test_data
)

class TestLoginPage:
    @with_mock_driver("login")
    @with_test_data("user")
    def test_login_with_utilities(self, driver, test_data):
        """Test login using utilities"""
        # Arrange is handled by decorators
        
        # Act
        # Navigate and perform login
        
        # Assert
        TestAssertions.assert_page_loaded(driver)
        assert test_data["fields"]["email"] == "user@example.com"
```

### Complex Test with Context Manager

```python
import pytest
from utils.test_utilities import TestContext, TestDataFactory, WebDriverFactory

class TestComplexWorkflow:
    def test_complex_workflow(self):
        def setup_context(ctx):
            ctx.add_data("driver", WebDriverFactory.create_complex_page())
            ctx.add_data("user_data", TestDataFactory.create_user_data())
            ctx.add_data("admin_data", TestDataFactory.create_admin_data())
        
        with TestContext(setup_func=setup_context) as ctx:
            driver = ctx.get_data("driver")
            user_data = ctx.get_data("user_data")
            
            # Complex test logic here
            TestAssertions.assert_page_loaded(driver)
            assert user_data["fields"]["email"] == "user@example.com"
```

### Parametrized Tests

```python
import pytest
from utils.test_utilities import WebDriverFactory, TestAssertions

class TestDifferentPages:
    @pytest.mark.parametrize("page_type,expected_forms", [
        ("login", 1),
        ("registration", 1),
        ("contact", 1),
        ("complex", 2),
    ])
    def test_different_page_types(self, page_type, expected_forms):
        # Create appropriate driver based on page type
        if page_type == "login":
            driver = WebDriverFactory.create_login_page()
        elif page_type == "registration":
            driver = WebDriverFactory.create_registration_page()
        elif page_type == "contact":
            driver = WebDriverFactory.create_contact_page()
        else:
            driver = WebDriverFactory.create_complex_page()
        
        # Test the driver
        TestAssertions.assert_page_loaded(driver)
        assert len(driver.find_elements.return_value) == expected_forms
```

## Best Practices

### 1. Use Factories for Common Scenarios
```python
# Good
driver = WebDriverFactory.create_login_page()

# Avoid
driver = WebDriverBuilder().with_title("Login").with_url("/login")...
```

### 2. Use Builders for Custom Scenarios
```python
# Good for custom requirements
custom_form = (FormBuilder("custom_form")
               .with_action("/custom")
               .add_input(WebElementBuilder("text").with_name("custom_field"))
               .build())
```

### 3. Use Decorators for Simple Setup
```python
# Good
@with_mock_driver("login")
@with_test_data("user")
def test_simple(driver, test_data):
    pass
```

### 4. Use Context Manager for Complex Setup
```python
# Good for complex scenarios
with TestContext(setup_func=complex_setup) as ctx:
    # Multiple setup steps
    pass
```

### 5. Use TestAssertions for Consistent Verification
```python
# Good
TestAssertions.assert_page_loaded(driver)
TestAssertions.assert_validation_success(result)

# Avoid
assert driver.title is not None
assert result.success is True
```

## Integration with NEO Framework

The test utilities are automatically integrated into the NEO Framework generation process:

1. **Automatic Import**: Generated tests automatically import required utilities
2. **Enhanced Tests**: Both standard and enhanced versions of tests are generated
3. **Best Practices**: Generated tests follow utility best practices
4. **Examples**: Complete examples are included in the generated framework

## Migration from Standard Tests

To migrate existing tests to use utilities:

1. **Replace Manual Setup** with Factories/Builders
2. **Replace Manual Assertions** with TestAssertions
3. **Replace Manual Mocking** with MockManager
4. **Add Decorators** for simple setup scenarios
5. **Use Context Manager** for complex scenarios

## Performance Considerations

- **Factory Objects**: Cached and reused for efficiency
- **Builder Objects**: Created on-demand for flexibility
- **Mock Objects**: Lightweight and fast
- **Decorators**: Minimal overhead, maximum convenience

## Conclusion

The NEO Framework Test Utilities provide a comprehensive solution for writing maintainable, readable, and efficient tests. By following the patterns and best practices outlined in this guide, you can significantly improve your test development productivity and code quality.
