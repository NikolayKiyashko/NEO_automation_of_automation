# NEO Python Test Framework for nkiyashko.ru

## Overview
This is an automated test framework for testing the nkiyashko.ru website, generated based on comprehensive analysis and user requirements.

## Features
- **Comprehensive Test Coverage**: 15 test scenarios across multiple categories
- **Page Object Model**: Clean, maintainable test structure
- **Multi-Browser Support**: Chrome, Firefox support
- **Parallel Execution**: Run tests in parallel for faster execution
- **Rich Reporting**: HTML and Allure reports
- **CI/CD Ready**: GitHub Actions and Jenkins integration

## Test Categories
- **Smoke_Tests**: 2 tests
- **Functional_Tests**: 3 tests
- **Ui_Tests**: 2 tests
- **Api_Tests**: 1 tests
- **Security_Tests**: 2 tests
- **Performance_Tests**: 1 tests
- **Accessibility_Tests**: 2 tests
- **Mobile_Tests**: 2 tests

## Installation

1. Install Python 3.8+
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install browser drivers:
```bash
# Chrome driver will be installed automatically
# For Firefox, GeckoDriver will be installed automatically
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run specific test categories
```bash
# Smoke tests
pytest -m smoke

# Functional tests
pytest -m functional

# UI tests
pytest -m ui

# Security tests
pytest -m security
```

### Run with specific browser
```bash
BROWSER=firefox pytest
```

### Run in headless mode
```bash
HEADLESS=true pytest
```

## Test Structure

```
src/
├── pages/           # Page Object Model classes
├── tests/           # Test files organized by category
├── locators/        # Element locators
├── utils/           # Utility functions
└── config/          # Configuration settings
```

## Configuration

Create a `.env` file to customize settings:

```env
BROWSER=chrome
HEADLESS=true
WINDOW_WIDTH=1920
WINDOW_HEIGHT=1080
IMPLICIT_WAIT=10
EXPLICIT_WAIT=20
```

## Reports

- **HTML Reports**: `reports/report.html`
- **Allure Reports**: `reports/allure-results/`
- **Coverage Reports**: `reports/coverage/`

## Generated on
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Based on Analysis
- Website: https://nkiyashko.ru
- Analysis Date: {datetime.now().strftime("%Y-%m-%d")}
- Test Scenarios: {sum(len(category) for category in test_scenarios["test_categories"].values())}
