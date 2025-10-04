# Enterprise Testing Framework - Python + Selenium

## [START] Overview

This is a comprehensive enterprise-grade testing framework built with Python and Selenium WebDriver. It implements industry best practices including Page Object Model, Component Object Pattern, Factory Pattern, and advanced reporting with Allure.

## [BUILD] Architecture

### **Core Components**
- **E2E Tests**: End-to-end web application testing with Selenium
- **API Tests**: Unit, integration, and load testing for REST APIs
- **Security Tests**: Vulnerability scanning and security testing
- **Page Object Model**: Maintainable and reusable page objects
- **Component Object Pattern**: Reusable UI components
- **Factory Pattern**: Dynamic object creation and management

### **Advanced Features**
- **Parallel Execution**: Multi-threaded test execution
- **Cross-Browser Testing**: Chrome, Firefox, Edge support
- **Mobile Testing**: Responsive design testing
- **Database Integration**: PostgreSQL, Redis, MongoDB support
- **Allure Reporting**: Comprehensive test reporting
- **Docker Support**: Containerized test execution
- **CI/CD Integration**: GitHub Actions, GitLab CI, Jenkins

## 📁 Project Structure

```
enterprise_framework_python/
├── e2e_tests/                    # E2E web application tests
│   ├── pages/                    # Page Object Model
│   ├── components/               # Component Object Pattern
│   └── test_suites/              # Test suites organization
├── api_tests/                    # API testing
│   ├── unit_tests/               # Unit tests for APIs
│   ├── integration_tests/        # Integration tests
│   └── load_tests/               # Load and performance tests
├── security_tests/               # Security testing
├── utils/                        # Utilities and helpers
├── test_data/                    # Test data management
├── settings/                     # Configuration management
├── docs/                         # Documentation
├── locators/                     # Element locators
├── reports/                      # Test reports and screenshots
├── requirements.txt              # Python dependencies
├── pytest.ini                   # Pytest configuration
└── env.example                   # Environment variables
```

## [TOOL] Installation

### **Prerequisites**
- Python 3.8+
- pip
- Chrome/Firefox/Edge browsers
- Docker (optional)

### **Setup**
```bash
# Clone the repository
git clone <repository-url>
cd enterprise_framework_python

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment configuration
cp env.example .env

# Install browsers (if not using Docker)
playwright install
```

## [START] Quick Start

### **Running Tests**
```bash
# Run all tests
pytest

# Run E2E tests
pytest e2e_tests/ -v

# Run API tests
pytest api_tests/ -v

# Run security tests
pytest security_tests/ -v

# Run with specific browser
pytest --browser=chrome

# Run in headless mode
pytest --headless=true

# Run in parallel
pytest -n 4

# Run with Allure reporting
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

### **Docker Execution**
```bash
# Start infrastructure
docker-compose up -d

# Run Python tests
docker-compose --profile python up python-test-runner

# View Allure reports
open http://localhost:5050
```

## [STATS] Test Types

### **E2E Tests**
- **Smoke Tests**: Critical functionality verification
- **Regression Tests**: Full feature testing
- **Cross-Browser Tests**: Multi-browser compatibility
- **Mobile Tests**: Responsive design testing

### **API Tests**
- **Unit Tests**: Individual API endpoint testing
- **Integration Tests**: API workflow testing
- **Load Tests**: Performance and scalability testing
- **Contract Tests**: API contract validation

### **Security Tests**
- **SQL Injection**: Database security testing
- **XSS Protection**: Cross-site scripting prevention
- **Authentication**: Security bypass testing
- **Data Encryption**: Data protection verification

## [FIX] Configuration

### **Environment Variables**
```bash
# Browser Configuration
BROWSER=chrome
HEADLESS=true
WINDOW_WIDTH=1920
WINDOW_HEIGHT=1080

# URLs
BASE_URL=https://example.com
API_URL=https://api.example.com

# Database
DB_HOST=localhost
DB_PORT=5432
DB_NAME=test_db

# Parallel Execution
PARALLEL_WORKERS=4
```

### **Pytest Configuration**
```ini
[tool:pytest]
testpaths = e2e_tests, api_tests, security_tests
addopts = --verbose --html=reports/report.html
markers =
    smoke: Smoke tests
    regression: Regression tests
    e2e: End-to-end tests
    api: API tests
    security: Security tests
```

## 📈 Reporting

### **Allure Reports**
- **Test Results**: Detailed test execution results
- **Screenshots**: Automatic failure screenshots
- **Videos**: Test execution recordings
- **Logs**: Detailed execution logs
- **Metrics**: Performance and timing data

### **HTML Reports**
- **Test Summary**: Pass/fail statistics
- **Coverage Reports**: Code coverage analysis
- **Performance Metrics**: Response time analysis

## [DOCKER] Docker Support

### **Infrastructure Services**
- **Selenium Grid**: Multi-browser testing
- **Allure Server**: Report hosting
- **PostgreSQL**: Test database
- **Redis**: Caching layer
- **MongoDB**: Document storage

### **Running with Docker**
```bash
# Start all services
docker-compose up -d

# Run specific test profile
docker-compose --profile python up

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## [UPDATE] CI/CD Integration

### **GitHub Actions**
```yaml
name: Test Suite
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: pytest --alluredir=reports/allure-results
      - name: Upload Allure results
        uses: simple-elf/allure-report-action@master
        with:
          allure_results: reports/allure-results
```

## 📚 Best Practices

### **Page Object Model**
```python
class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.username_field = Locators.LoginPage.USERNAME_FIELD
        self.password_field = Locators.LoginPage.PASSWORD_FIELD
        self.login_button = Locators.LoginPage.LOGIN_BUTTON
    
    def login(self, username, password):
        self.send_keys(self.username_field, username)
        self.send_keys(self.password_field, password)
        self.click_element(self.login_button)
        return DashboardPage(self.driver)
```

### **Component Object Pattern**
```python
class HeaderComponent(BaseComponent):
    def __init__(self, driver):
        super().__init__(driver, Locators.Header.CONTAINER)
        self.logo = Locators.Header.LOGO
        self.navigation_menu = Locators.Header.NAVIGATION_MENU
    
    def click_logo(self):
        self.click_element_in_container(self.logo)
```

### **Factory Pattern**
```python
class PageFactory:
    @staticmethod
    def create_page(page_name, driver):
        pages = {
            'login': LoginPage,
            'dashboard': DashboardPage,
            'profile': ProfilePage
        }
        return pages[page_name](driver)
```

## 🐛 Troubleshooting

### **Common Issues**
1. **Browser Driver Issues**: Ensure correct driver versions
2. **Timeout Issues**: Adjust wait times in configuration
3. **Parallel Execution**: Check worker count settings
4. **Docker Issues**: Verify container networking

### **Debug Mode**
```bash
# Run with debug logging
pytest --log-cli-level=DEBUG

# Run specific test with debugging
pytest test_login.py::test_user_login -v -s

# Run with browser visible
pytest --headless=false
```

## 📞 Support

For questions and support:
- **Documentation**: Check the `docs/` folder
- **Issues**: Create GitHub issues
- **Discussions**: Use GitHub discussions

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Built with ❤️ by the NEO Framework Team**

