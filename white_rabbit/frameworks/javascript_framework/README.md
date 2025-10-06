# NEO JavaScript Test Framework for nkiyashko.ru

## Overview
This is an automated test framework for testing the nkiyashko.ru website, generated based on comprehensive analysis and user requirements.

## Features
- **Comprehensive Test Coverage**: 15 test scenarios across multiple categories
- **Page Object Model**: Clean, maintainable test structure
- **Multi-Browser Support**: Chrome, Firefox, Safari support
- **Mobile Testing**: iOS and Android device testing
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

1. Install Node.js 18+
2. Install dependencies:
```bash
npm install
```

3. Install Playwright browsers:
```bash
npm run install:browsers
```

## Running Tests

### Run all tests
```bash
npm test
```

### Run specific test categories
```bash
# Smoke tests
npm run test:smoke

# Functional tests
npm run test:functional

# UI tests
npm run test:ui

# Security tests
npm run test:security

# Mobile tests
npm run test:mobile
```

### Run with specific browser
```bash
npx playwright test --project=chromium
npx playwright test --project=firefox
npx playwright test --project=webkit
```

### Run in headed mode
```bash
npm run test:headed
```

### Debug tests
```bash
npm run test:debug
```

## Test Structure

```
src/
├── pages/           # Page Object Model classes
├── tests/           # Test files organized by category
├── locators/        # Element locators
└── utils/           # Utility functions
```

## Configuration

Create a `.env` file to customize settings:

```env
BASE_URL=https://nkiyashko.ru
HEADLESS=true
BROWSER=chromium
```

## Reports

- **HTML Reports**: `playwright-report/`
- **Allure Reports**: `reports/allure-results/`

## Generated on
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Based on Analysis
- Website: https://nkiyashko.ru
- Analysis Date: {datetime.now().strftime("%Y-%m-%d")}
- Test Scenarios: {sum(len(category) for category in test_scenarios["test_categories"].values())}
