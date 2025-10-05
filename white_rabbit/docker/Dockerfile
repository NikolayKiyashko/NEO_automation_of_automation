# Ultimate Test Framework - Dockerfile
# Multi-stage build for optimized test execution

FROM python:3.11-slim as base

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DEBIAN_FRONTEND=noninteractive

# Install system dependencies
RUN apt-get update && apt-get install -y \
    wget \
    unzip \
    curl \
    gnupg \
    software-properties-common \
    apt-transport-https \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Install Chrome
RUN wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add - \
    && echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list \
    && apt-get update \
    && apt-get install -y google-chrome-stable \
    && rm -rf /var/lib/apt/lists/*

# Install ChromeDriver
RUN CHROME_VERSION=$(google-chrome --version | awk '{print $3}' | cut -d'.' -f1-3) \
    && CHROMEDRIVER_VERSION=$(curl -s "https://chromedriver.storage.googleapis.com/LATEST_RELEASE_$CHROME_VERSION") \
    && wget -O /tmp/chromedriver.zip "https://chromedriver.storage.googleapis.com/$CHROMEDRIVER_VERSION/chromedriver_linux64.zip" \
    && unzip /tmp/chromedriver.zip -d /usr/local/bin/ \
    && chmod +x /usr/local/bin/chromedriver

# Install Firefox (optional)
RUN apt-get update && apt-get install -y \
    firefox-esr \
    && rm -rf /var/lib/apt/lists/*

# Install GeckoDriver
RUN GECKODRIVER_VERSION=$(curl -s "https://api.github.com/repos/mozilla/geckodriver/releases/latest" | grep '"tag_name":' | sed -E 's/.*"([^"]+)".*/\1/') \
    && wget -O /tmp/geckodriver.tar.gz "https://github.com/mozilla/geckodriver/releases/download/$GECKODRIVER_VERSION/geckodriver-$GECKODRIVER_VERSION-linux64.tar.gz" \
    && tar -xzf /tmp/geckodriver.tar.gz -C /usr/local/bin/ \
    && chmod +x /usr/local/bin/geckodriver

# Install Node.js (for JavaScript-based testing tools)
RUN curl -fsSL https://deb.nodesource.com/setup_18.x | bash - \
    && apt-get install -y nodejs

# Create app directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create directories for reports and logs
RUN mkdir -p reports/allure reports/screenshots reports/logs reports/performance reports/security

# Set permissions
RUN chmod +x scripts/*.sh 2>/dev/null || true

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health', timeout=5)" || exit 1

# Default command
CMD ["python", "-m", "pytest", "src/tests/", "--alluredir=reports/allure", "-v", "--tb=short"]


# Production stage
FROM base as production

# Install additional production dependencies
RUN pip install --no-cache-dir \
    gunicorn \
    supervisor

# Copy production configuration
COPY docker/supervisord.conf /etc/supervisor/conf.d/supervisord.conf
COPY docker/nginx.conf /etc/nginx/nginx.conf

# Install nginx
RUN apt-get update && apt-get install -y nginx \
    && rm -rf /var/lib/apt/lists/*

# Expose ports
EXPOSE 80 443 8000

# Production command
CMD ["/usr/bin/supervisord", "-c", "/etc/supervisor/conf.d/supervisord.conf"]


# Development stage
FROM base as development

# Install development dependencies
RUN pip install --no-cache-dir \
    pytest-xdist \
    pytest-cov \
    pytest-mock \
    black \
    flake8 \
    mypy \
    pre-commit

# Install development tools
RUN apt-get update && apt-get install -y \
    vim \
    git \
    && rm -rf /var/lib/apt/lists/*

# Set development environment
ENV PYTHONPATH=/app
ENV TEST_ENVIRONMENT=development

# Development command
CMD ["python", "-m", "pytest", "src/tests/", "--alluredir=reports/allure", "-v", "--cov=src", "--cov-report=html"]


# Security testing stage
FROM base as security

# Install security testing tools
RUN pip install --no-cache-dir \
    bandit \
    safety \
    semgrep

# Install additional security tools
RUN apt-get update && apt-get install -y \
    nmap \
    nikto \
    && rm -rf /var/lib/apt/lists/*

# Copy security test configuration
COPY security/bandit.yaml /app/bandit.yaml

# Security testing command
CMD ["python", "-m", "bandit", "-r", "src/", "-f", "json", "-o", "reports/security/bandit-report.json"]


# Performance testing stage
FROM base as performance

# Install performance testing tools
RUN pip install --no-cache-dir \
    locust \
    wrk \
    hey

# Install additional performance tools
RUN apt-get update && apt-get install -y \
    apache2-utils \
    && rm -rf /var/lib/apt/lists/*

# Performance testing command
CMD ["locust", "-f", "performance/locustfile.py", "--host=http://localhost:8000"]


# Multi-stage build for different test types
FROM base as test-runner

# Copy test configuration
COPY docker/test-runner.sh /usr/local/bin/test-runner.sh
RUN chmod +x /usr/local/bin/test-runner.sh

# Set test environment variables
ENV PYTHONPATH=/app
ENV ALLURE_RESULTS_DIR=/app/reports/allure
ENV SCREENSHOTS_DIR=/app/reports/screenshots

# Test runner command
CMD ["/usr/local/bin/test-runner.sh"]


# Visual testing stage
FROM base as visual

# Install visual testing dependencies
RUN pip install --no-cache-dir \
    opencv-python \
    pillow \
    scikit-image \
    matplotlib \
    seaborn \
    imageio

# Install additional visual tools
RUN apt-get update && apt-get install -y \
    imagemagick \
    && rm -rf /var/lib/apt/lists/*

# Create visual test directories
RUN mkdir -p reports/visual/baselines reports/visual/differences

# Visual testing command
CMD ["python", "-m", "pytest", "src/tests/visual/", "--alluredir=reports/allure/visual", "-v", "--tb=short"]


# Accessibility testing stage
FROM base as accessibility

# Install accessibility testing dependencies
RUN pip install --no-cache-dir \
    axe-selenium-python \
    pa11y-python \
    a11y

# Install additional accessibility tools
RUN npm install -g pa11y

# Accessibility testing command
CMD ["python", "-m", "pytest", "src/tests/accessibility/", "--alluredir=reports/allure/accessibility", "-v", "--tb=short"]


# AI testing stage
FROM base as ai

# Install AI/ML dependencies
RUN pip install --no-cache-dir \
    openai \
    tensorflow \
    scikit-learn \
    opencv-python \
    pytesseract

# Install additional AI tools
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    tesseract-ocr-eng \
    && rm -rf /var/lib/apt/lists/*

# AI testing command
CMD ["python", "-m", "pytest", "src/tests/ai_generated/", "--alluredir=reports/allure/ai_generated", "-v", "--tb=short"]


# Data validation testing stage
FROM base as data

# Install data validation dependencies
RUN pip install --no-cache-dir \
    pandas \
    numpy \
    faker \
    jsonschema \
    pydantic

# Data validation testing command
CMD ["python", "-m", "pytest", "src/tests/data_validation/", "--alluredir=reports/allure/data_validation", "-v", "--tb=short"]


# Cross-browser testing stage
FROM base as cross-browser

# Install cross-browser testing dependencies
RUN pip install --no-cache-dir \
    selenium-grid \
    browserstack-sdk

# Cross-browser testing command
CMD ["python", "-m", "pytest", "src/tests/cross_browser/", "--alluredir=reports/allure/cross_browser", "-v", "--tb=short"]


# Responsive testing stage
FROM base as responsive

# Install responsive testing dependencies
RUN pip install --no-cache-dir \
    selenium-wire \
    playwright

# Install Playwright browsers
RUN playwright install chromium firefox webkit

# Responsive testing command
CMD ["python", "-m", "pytest", "src/tests/responsive/", "--alluredir=reports/allure/responsive", "-v", "--tb=short"]


# Usability testing stage
FROM base as usability

# Install usability testing dependencies
RUN pip install --no-cache-dir \
    selenium-wire \
    beautifulsoup4

# Usability testing command
CMD ["python", "-m", "pytest", "src/tests/usability/", "--alluredir=reports/allure/usability", "-v", "--tb=short"]


# Compatibility testing stage
FROM base as compatibility

# Install compatibility testing dependencies
RUN pip install --no-cache-dir \
    selenium-grid \
    browserstack-sdk \
    crossbrowsertesting

# Compatibility testing command
CMD ["python", "-m", "pytest", "src/tests/compatibility/", "--alluredir=reports/allure/compatibility", "-v", "--tb=short"]


# Smoke testing stage
FROM base as smoke

# Install smoke testing dependencies (minimal)
RUN pip install --no-cache-dir \
    requests \
    selenium

# Smoke testing command
CMD ["python", "-m", "pytest", "src/tests/smoke/", "--alluredir=reports/allure/smoke", "-v", "--tb=short"]


# Regression testing stage
FROM base as regression

# Install regression testing dependencies
RUN pip install --no-cache-dir \
    selenium-wire \
    pytest-html \
    pytest-xdist

# Regression testing command
CMD ["python", "-m", "pytest", "src/tests/regression/", "--alluredir=reports/allure/regression", "-v", "--tb=short", "-n", "auto"]
