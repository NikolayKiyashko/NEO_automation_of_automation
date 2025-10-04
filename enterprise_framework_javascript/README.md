# Enterprise Test Automation Framework - JavaScript+Playwright

A comprehensive, enterprise-grade test automation framework built with JavaScript and Playwright, incorporating industry best practices and advanced testing capabilities.

## [START] Features

- **Page Object Model (POM)** - Clean, maintainable test structure
- **Component Object Pattern (COP)** - Reusable UI components
- **Factory Pattern** - Dynamic test object creation
- **Multi-browser Support** - Chrome, Firefox, Safari, Edge
- **Mobile Testing** - iOS and Android device simulation
- **Parallel Execution** - Run tests across multiple browsers simultaneously
- **Advanced Reporting** - Allure, HTML, JSON, JUnit reports
- **CI/CD Integration** - GitHub Actions, GitLab CI, Jenkins
- **Docker Support** - Containerized test execution
- **Performance Testing** - Load, stress, and endurance tests
- **Security Testing** - OWASP ZAP integration
- **API Testing** - REST and GraphQL support
- **Visual Testing** - Screenshot and video capture
- **Accessibility Testing** - WCAG compliance validation
- **Data-driven Testing** - External data sources support
- **Cross-platform** - Windows, macOS, Linux support

## 📁 Project Structure

```
enterprise_framework_javascript/
├── e2e_tests/                    # End-to-end test suites
│   ├── tests/                    # Test files
│   ├── pages/                    # Page Object Models
│   ├── components/               # Component Object Models
│   ├── utils/                    # Utility functions
│   └── fixtures/                 # Test fixtures
├── test_data/                    # Test data management
├── locators/                     # Element locators
├── settings/                     # Configuration files
├── reports/                      # Test reports
├── screenshots/                  # Screenshots on failure
├── load_tests/                   # Performance tests
├── security_tests/               # Security tests
├── unit_tests/                   # Unit tests
├── integration_tests/            # Integration tests
├── utils/                        # Framework utilities
├── docs/                         # Documentation
├── docker-compose.yml            # Docker services
├── Dockerfile                    # Docker configuration
├── playwright.config.js          # Playwright configuration
└── package.json                  # Dependencies
```

## [TOOL] Installation

### Prerequisites

- Node.js 16+ 
- npm or yarn
- Docker (optional)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd enterprise_framework_javascript
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Install Playwright browsers**
   ```bash
   npx playwright install
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

## [START] Quick Start

### Running Tests

```bash
# Run all tests
npm test

# Run specific test file
npx playwright test login.test.js

# Run tests in specific browser
npx playwright test --project=chrome

# Run tests in headed mode
npx playwright test --headed

# Run tests in debug mode
npx playwright test --debug
```

### Docker Execution

```bash
# Start all services
docker-compose up -d

# Run tests
docker-compose run playwright-tests

# View reports
open http://localhost:5050
```

## 📖 Usage Examples

### Page Object Model

```javascript
const LoginPage = require('./pages/LoginPage');

test('should login successfully', async ({ page }) => {
    const loginPage = new LoginPage(page);
    await loginPage.navigateToLoginPage();
    await loginPage.login('username', 'password');
    expect(await loginPage.isLoginSuccessful()).toBe(true);
});
```

### Component Object Pattern

```javascript
const HeaderComponent = require('./components/HeaderComponent');

test('should display header', async ({ page }) => {
    const header = new HeaderComponent(page);
    expect(await header.isHeaderVisible()).toBe(true);
});
```

### Data-driven Testing

```javascript
const TestData = require('./test_data/TestData');

test('should handle multiple credentials', async ({ page }) => {
    const credentials = TestData.getMultipleCredentials();
    const loginPage = new LoginPage(page);
    
    for (const cred of credentials) {
        await loginPage.login(cred.username, cred.password);
        expect(await loginPage.isLoginSuccessful()).toBe(cred.expectedResult === 'success');
    }
});
```

## [FIX] Configuration

### Playwright Configuration

```javascript
// playwright.config.js
module.exports = defineConfig({
    testDir: './e2e_tests',
    timeout: 30000,
    use: {
        baseURL: 'http://localhost:3000',
        viewport: { width: 1280, height: 720 },
        screenshot: 'only-on-failure',
        video: 'retain-on-failure'
    },
    projects: [
        { name: 'chrome', use: { ...devices['Desktop Chrome'] } },
        { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
        { name: 'mobile', use: { ...devices['Pixel 5'] } }
    ]
});
```

### Test Data Configuration

```javascript
// test_data/TestData.js
class TestData {
    static getValidCredentials() {
        return {
            username: 'testuser',
            password: 'testpass'
        };
    }
    
    static getInvalidCredentials() {
        return {
            username: 'invalid',
            password: 'wrong'
        };
    }
}
```

## [STATS] Reporting

### Allure Reports

```bash
# Generate Allure report
npx allure generate reports/allure --clean
npx allure open
```

### HTML Reports

```bash
# View HTML report
open reports/html/index.html
```

## [DOCKER] Docker Support

### Docker Compose Services

- **playwright-tests** - Test execution
- **web-app** - Test application
- **allure-server** - Report server
- **postgresql** - Database
- **redis** - Cache
- **prometheus** - Monitoring
- **grafana** - Dashboards

### Custom Dockerfile

```dockerfile
FROM mcr.microsoft.com/playwright:v1.40.0-focal

WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .

CMD ["npx", "playwright", "test"]
```

## [UPDATE] CI/CD Integration

### GitHub Actions

```yaml
name: Playwright Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      - run: npm install
      - run: npx playwright install
      - run: npx playwright test
      - uses: actions/upload-artifact@v3
        with:
          name: playwright-report
          path: reports/
```

## 🧪 Advanced Testing

### Performance Testing

```bash
# Run load tests
npm run test:load

# Run stress tests
npm run test:stress
```

### Security Testing

```bash
# Run security tests
npm run test:security

# Run OWASP ZAP scan
npm run test:zap
```

### Visual Testing

```bash
# Run visual tests
npm run test:visual

# Update visual baselines
npm run test:visual:update
```

## 📚 Documentation

- [User Guide](docs/USER_GUIDE.md)
- [Technical Documentation](docs/TECHNICAL_DOCUMENTATION.md)
- [API Reference](docs/API_REFERENCE.md)
- [Deployment Guide](docs/DEPLOYMENT_GUIDE.md)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Issues**: [GitHub Issues](https://github.com/your-repo/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-repo/discussions)
- **Documentation**: [Wiki](https://github.com/your-repo/wiki)

## [MAP] Roadmap

- [ ] Visual regression testing
- [ ] Mobile app testing
- [ ] API testing enhancements
- [ ] Performance monitoring
- [ ] Security scanning
- [ ] Test data management
- [ ] Cross-browser testing
- [ ] Parallel execution optimization