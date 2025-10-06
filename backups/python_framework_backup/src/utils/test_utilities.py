"""
Universal Test Utilities for NEO Framework
High-level classes for generating readable and maintainable tests
"""

import pytest
from unittest.mock import Mock, patch
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Union
from abc import ABC, abstractmethod


# =============================================================================
# BASE CLASSES
# =============================================================================

class TestBuilder(ABC):
    """Base class for all test builders"""
    
    def __init__(self):
        self._object = {}
    
    @abstractmethod
    def build(self):
        """Build the final object"""
        pass


class TestFactory(ABC):
    """Base class for all test factories"""
    
    @staticmethod
    @abstractmethod
    def create_default():
        """Create default test object"""
        pass


class TestHelper(ABC):
    """Base class for test helpers"""
    
    @staticmethod
    @abstractmethod
    def assert_success(result):
        """Assert successful result"""
        pass


# =============================================================================
# WEB ELEMENT BUILDERS
# =============================================================================

class WebElementBuilder(TestBuilder):
    """Builder for creating web elements"""
    
    def __init__(self, element_type: str = "input"):
        super().__init__()
        self._object = {
            "type": element_type,
            "name": f"element_{id(self)}",
            "required": False,
            "visible": True,
            "enabled": True,
            "attributes": {}
        }
    
    def with_type(self, element_type: str):
        self._object["type"] = element_type
        return self
    
    def with_name(self, name: str):
        self._object["name"] = name
        return self
    
    def with_id(self, element_id: str):
        self._object["attributes"]["id"] = element_id
        return self
    
    def with_class(self, class_name: str):
        self._object["attributes"]["class"] = class_name
        return self
    
    def with_placeholder(self, placeholder: str):
        self._object["attributes"]["placeholder"] = placeholder
        return self
    
    def required(self):
        self._object["required"] = True
        return self
    
    def hidden(self):
        self._object["visible"] = False
        return self
    
    def disabled(self):
        self._object["enabled"] = False
        return self
    
    def with_attribute(self, key: str, value: str):
        self._object["attributes"][key] = value
        return self
    
    def build(self):
        return self._object.copy()


class FormBuilder(TestBuilder):
    """Builder for creating forms"""
    
    def __init__(self, form_name: str = "test_form"):
        super().__init__()
        self._object = {
            "name": form_name,
            "action": "/submit",
            "method": "POST",
            "inputs": [],
            "buttons": [],
            "attributes": {}
        }
    
    def with_action(self, action: str):
        self._object["action"] = action
        return self
    
    def with_method(self, method: str):
        self._object["method"] = method
        return self
    
    def with_id(self, form_id: str):
        self._object["attributes"]["id"] = form_id
        return self
    
    def add_input(self, input_builder: WebElementBuilder):
        self._object["inputs"].append(input_builder.build())
        return self
    
    def add_button(self, button_builder: WebElementBuilder):
        self._object["buttons"].append(button_builder.build())
        return self
    
    def build(self):
        return self._object.copy()


class WebDriverBuilder(TestBuilder):
    """Builder for creating mock WebDriver objects"""
    
    def __init__(self):
        super().__init__()
        self._object = {
            "title": "Test Page",
            "current_url": "https://example.com",
            "forms": [],
            "buttons": [],
            "inputs": [],
            "attributes": {}
        }
    
    def with_title(self, title: str):
        self._object["title"] = title
        return self
    
    def with_url(self, url: str):
        self._object["current_url"] = url
        return self
    
    def with_forms(self, forms: List[Dict]):
        self._object["forms"] = forms
        return self
    
    def add_form(self, form_builder: FormBuilder):
        self._object["forms"].append(form_builder.build())
        return self
    
    def with_buttons(self, buttons: List[Dict]):
        self._object["buttons"] = buttons
        return self
    
    def with_inputs(self, inputs: List[Dict]):
        self._object["inputs"] = inputs
        return self
    
    def build(self):
        # Create mock WebDriver
        driver = Mock()
        driver.title = self._object["title"]
        driver.current_url = self._object["current_url"]
        
        # Mock form elements
        mock_forms = []
        for form_data in self._object["forms"]:
            mock_form = Mock()
            mock_form.get_attribute.side_effect = lambda attr, data=form_data: data.get("attributes", {}).get(attr, "")
            mock_form.find_elements.return_value = []
            mock_forms.append(mock_form)
        
        driver.find_elements.return_value = mock_forms
        driver.execute_script = Mock(return_value={})
        
        return driver


# =============================================================================
# TEST DATA BUILDERS
# =============================================================================

class TestDataBuilder(TestBuilder):
    """Builder for creating test data"""
    
    def __init__(self, data_type: str = "user"):
        super().__init__()
        self._object = {
            "type": data_type,
            "fields": {},
            "required_fields": [],
            "validation_rules": {}
        }
    
    def with_field(self, field_name: str, value: Any, required: bool = False):
        self._object["fields"][field_name] = value
        if required:
            self._object["required_fields"].append(field_name)
        return self
    
    def with_validation(self, field_name: str, rule: str, value: Any):
        if field_name not in self._object["validation_rules"]:
            self._object["validation_rules"][field_name] = {}
        self._object["validation_rules"][field_name][rule] = value
        return self
    
    def email_field(self, field_name: str = "email", value: str = "test@example.com"):
        return self.with_field(field_name, value, True).with_validation(field_name, "format", "email")
    
    def phone_field(self, field_name: str = "phone", value: str = "+1234567890"):
        return self.with_field(field_name, value, True).with_validation(field_name, "format", "phone")
    
    def password_field(self, field_name: str = "password", value: str = "testpass123"):
        return self.with_field(field_name, value, True).with_validation(field_name, "min_length", 8)
    
    def age_field(self, field_name: str = "age", value: int = 25):
        return self.with_field(field_name, value, True).with_validation(field_name, "min", 18).with_validation(field_name, "max", 120)
    
    def build(self):
        return self._object.copy()


# =============================================================================
# FACTORY CLASSES
# =============================================================================

class WebElementFactory(TestFactory):
    """Factory for creating common web elements"""
    
    @staticmethod
    def create_email_input(name: str = "email"):
        return (WebElementBuilder("email")
                .with_name(name)
                .with_placeholder("Enter email address")
                .required()
                .build())
    
    @staticmethod
    def create_password_input(name: str = "password"):
        return (WebElementBuilder("password")
                .with_name(name)
                .with_placeholder("Enter password")
                .required()
                .build())
    
    @staticmethod
    def create_submit_button(text: str = "Submit"):
        return (WebElementBuilder("submit")
                .with_type("submit")
                .with_attribute("value", text)
                .build())
    
    @staticmethod
    def create_text_input(name: str, placeholder: str = ""):
        return (WebElementBuilder("text")
                .with_name(name)
                .with_placeholder(placeholder)
                .build())
    
    @staticmethod
    def create_select_dropdown(name: str, options: List[str]):
        element = (WebElementBuilder("select")
                  .with_name(name)
                  .with_attribute("options", options)
                  .build())
        return element


class FormFactory(TestFactory):
    """Factory for creating common forms"""
    
    @staticmethod
    def create_login_form():
        return (FormBuilder("login_form")
                .with_action("/login")
                .with_method("POST")
                .with_id("login-form")
                .add_input(WebElementBuilder().with_type("email").with_name("email").required())
                .add_input(WebElementBuilder().with_type("password").with_name("password").required())
                .add_button(WebElementBuilder().with_type("submit").with_attribute("value", "Login"))
                .build())
    
    @staticmethod
    def create_registration_form():
        return (FormBuilder("registration_form")
                .with_action("/register")
                .with_method("POST")
                .with_id("register-form")
                .add_input(WebElementBuilder().with_type("text").with_name("name").required())
                .add_input(WebElementBuilder().with_type("email").with_name("email").required())
                .add_input(WebElementBuilder().with_type("password").with_name("password").required())
                .add_input(WebElementBuilder().with_type("password").with_name("confirm_password").required())
                .add_button(WebElementBuilder().with_type("submit").with_attribute("value", "Register"))
                .build())
    
    @staticmethod
    def create_contact_form():
        return (FormBuilder("contact_form")
                .with_action("/contact")
                .with_method("POST")
                .with_id("contact-form")
                .add_input(WebElementBuilder().with_type("text").with_name("name").required())
                .add_input(WebElementBuilder().with_type("email").with_name("email").required())
                .add_input(WebElementBuilder().with_type("text").with_name("subject").required())
                .add_input(WebElementBuilder().with_type("textarea").with_name("message").required())
                .add_button(WebElementBuilder().with_type("submit").with_attribute("value", "Send Message"))
                .build())


class WebDriverFactory(TestFactory):
    """Factory for creating common WebDriver scenarios"""
    
    @staticmethod
    def create_login_page():
        return (WebDriverBuilder()
                .with_title("Login Page")
                .with_url("https://example.com/login")
                .add_form(FormFactory.create_login_form())
                .build())
    
    @staticmethod
    def create_registration_page():
        return (WebDriverBuilder()
                .with_title("Registration Page")
                .with_url("https://example.com/register")
                .add_form(FormFactory.create_registration_form())
                .build())
    
    @staticmethod
    def create_contact_page():
        return (WebDriverBuilder()
                .with_title("Contact Page")
                .with_url("https://example.com/contact")
                .add_form(FormFactory.create_contact_form())
                .build())
    
    @staticmethod
    def create_complex_page():
        return (WebDriverBuilder()
                .with_title("Complex Page")
                .with_url("https://example.com/complex")
                .add_form(FormFactory.create_login_form())
                .add_form(FormFactory.create_contact_form())
                .build())


class TestDataFactory(TestFactory):
    """Factory for creating common test data"""
    
    @staticmethod
    def create_user_data():
        return (TestDataBuilder("user")
                .email_field("email", "user@example.com")
                .password_field("password", "password123")
                .with_field("name", "Test User", True)
                .with_field("age", 25, True)
                .build())
    
    @staticmethod
    def create_admin_data():
        return (TestDataBuilder("admin")
                .email_field("email", "admin@example.com")
                .password_field("password", "admin123")
                .with_field("name", "Admin User", True)
                .with_field("role", "admin", True)
                .build())
    
    @staticmethod
    def create_invalid_data():
        return (TestDataBuilder("invalid")
                .with_field("email", "invalid-email", True)
                .with_field("password", "123", True)  # Too short
                .with_field("age", -5, True)  # Invalid age
                .build())
    
    @staticmethod
    def create_minimal_data():
        return (TestDataBuilder("minimal")
                .with_field("id", 1, True)
                .build())


# =============================================================================
# HELPER CLASSES
# =============================================================================

class MockManager:
    """Manager for handling complex mocking scenarios"""
    
    def __init__(self, target_object):
        self.target = target_object
        self.patches = []
    
    def patch_method(self, method_name: str, return_value: Any = None, side_effect: Any = None):
        """Add a method patch"""
        if side_effect:
            patch_config = {method_name: Mock(side_effect=side_effect)}
        else:
            patch_config = {method_name: Mock(return_value=return_value)}
        self.patches.append(patch.multiple(self.target, **patch_config))
        return self
    
    def patch_multiple(self, **kwargs):
        """Patch multiple methods at once"""
        self.patches.append(patch.multiple(self.target, **kwargs))
        return self
    
    def __enter__(self):
        """Enter context manager"""
        for patch_obj in self.patches:
            patch_obj.__enter__()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit context manager"""
        for patch_obj in self.patches:
            patch_obj.__exit__(exc_type, exc_val, exc_tb)


class TestAssertions:
    """Custom assertion helpers"""
    
    @staticmethod
    def assert_form_present(driver, form_id: str):
        """Assert that a form is present on the page"""
        forms = driver.find_elements.return_value
        form_ids = [form.get_attribute("id") for form in forms]
        assert form_id in form_ids, f"Form {form_id} not found on page"
    
    @staticmethod
    def assert_input_present(form, input_name: str):
        """Assert that an input is present in a form"""
        inputs = form.find_elements.return_value
        input_names = [inp.get_attribute("name") for inp in inputs]
        assert input_name in input_names, f"Input {input_name} not found in form"
    
    @staticmethod
    def assert_validation_success(result):
        """Assert successful validation result"""
        assert result.success is True, f"Validation failed: {getattr(result, 'errors', 'Unknown error')}"
        assert len(getattr(result, 'errors', [])) == 0, f"Validation errors found: {result.errors}"
    
    @staticmethod
    def assert_validation_failure(result, expected_errors: List[str]):
        """Assert validation failure with specific errors"""
        assert result.success is False, "Expected validation to fail"
        assert len(result.errors) > 0, "Expected validation errors"
        for error in expected_errors:
            assert error in result.errors, f"Expected error '{error}' not found in {result.errors}"
    
    @staticmethod
    def assert_page_loaded(driver, expected_title: str = None):
        """Assert that a page has loaded correctly"""
        assert driver.title is not None, "Page title is None"
        if expected_title:
            assert expected_title in driver.title, f"Expected '{expected_title}' in title, got '{driver.title}'"
    
    @staticmethod
    def assert_element_visible(element):
        """Assert that an element is visible"""
        assert element.is_displayed(), f"Element {element} is not visible"
    
    @staticmethod
    def assert_element_enabled(element):
        """Assert that an element is enabled"""
        assert element.is_enabled(), f"Element {element} is not enabled"


class TestContext:
    """Context manager for complex test setup"""
    
    def __init__(self, setup_func=None, teardown_func=None):
        self.setup_func = setup_func
        self.teardown_func = teardown_func
        self.context_data = {}
    
    def add_data(self, key: str, value: Any):
        """Add data to context"""
        self.context_data[key] = value
        return self
    
    def get_data(self, key: str):
        """Get data from context"""
        return self.context_data.get(key)
    
    def __enter__(self):
        """Enter context"""
        if self.setup_func:
            self.setup_func(self.context_data)
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit context"""
        if self.teardown_func:
            self.teardown_func(self.context_data)


# =============================================================================
# DECORATORS
# =============================================================================

def with_mock_driver(page_type: str = "login"):
    """Decorator for automatically setting up mock driver"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            if page_type == "login":
                driver = WebDriverFactory.create_login_page()
            elif page_type == "registration":
                driver = WebDriverFactory.create_registration_page()
            elif page_type == "contact":
                driver = WebDriverFactory.create_contact_page()
            else:
                driver = WebDriverFactory.create_complex_page()
            
            # Add driver to kwargs
            kwargs['driver'] = driver
            return func(*args, **kwargs)
        return wrapper
    return decorator


def with_test_data(data_type: str = "user"):
    """Decorator for automatically setting up test data"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            if data_type == "user":
                data = TestDataFactory.create_user_data()
            elif data_type == "admin":
                data = TestDataFactory.create_admin_data()
            elif data_type == "invalid":
                data = TestDataFactory.create_invalid_data()
            else:
                data = TestDataFactory.create_minimal_data()
            
            # Add data to kwargs
            kwargs['test_data'] = data
            return func(*args, **kwargs)
        return wrapper
    return decorator


def with_mock_service(service_name: str):
    """Decorator for automatically mocking services"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            # Create mock service
            mock_service = Mock()
            mock_service.process = Mock(return_value=Mock(success=True))
            mock_service.validate = Mock(return_value=Mock(is_valid=True, errors=[]))
            
            # Add service to kwargs
            kwargs[f'{service_name}_service'] = mock_service
            return func(*args, **kwargs)
        return wrapper
    return decorator


# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def create_test_scenario(name: str, description: str, steps: List[str], expected_result: str):
    """Create a standardized test scenario"""
    return {
        "name": name,
        "description": description,
        "steps": steps,
        "expected_result": expected_result,
        "type": "functional"
    }


def create_validation_test(field_name: str, test_cases: List[Dict]):
    """Create a validation test with multiple test cases"""
    return {
        "field": field_name,
        "test_cases": test_cases,
        "type": "validation"
    }


def create_performance_test(operation: str, max_duration: float):
    """Create a performance test"""
    return {
        "operation": operation,
        "max_duration": max_duration,
        "type": "performance"
    }


# =============================================================================
# EXAMPLE USAGE
# =============================================================================

class ExampleUsage:
    """Examples of how to use the test utilities"""
    
    def example_simple_test(self):
        """Example of a simple test using utilities"""
        # Arrange
        driver = WebDriverFactory.create_login_page()
        test_data = TestDataFactory.create_user_data()
        
        # Act
        # ... test logic ...
        
        # Assert
        TestAssertions.assert_page_loaded(driver, "Login Page")
        TestAssertions.assert_form_present(driver, "login-form")
    
    @with_mock_driver("login")
    @with_test_data("user")
    def example_decorated_test(self, driver, test_data):
        """Example of a test using decorators"""
        # Arrange is handled by decorators
        
        # Act
        # ... test logic ...
        
        # Assert
        TestAssertions.assert_page_loaded(driver)
    
    def example_complex_test(self):
        """Example of a complex test using context manager"""
        with TestContext() as ctx:
            # Setup
            ctx.add_data("driver", WebDriverFactory.create_complex_page())
            ctx.add_data("user_data", TestDataFactory.create_user_data())
            ctx.add_data("admin_data", TestDataFactory.create_admin_data())
            
            # Test logic using ctx.get_data("driver"), etc.
            
            # Assertions
            TestAssertions.assert_page_loaded(ctx.get_data("driver"))
