# Dockerfile for Python+Selenium Test Framework
# Multi-stage build for optimized image size

# =============================================================================
# BASE IMAGE
# =============================================================================
FROM python:3.11-slim as base

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    unzip \
    curl \
    && rm -rf /var/lib/apt/lists/*

# =============================================================================
# CHROME INSTALLATION
# =============================================================================
FROM base as chrome

# Install Chrome dependencies
RUN apt-get update && apt-get install -y \
    fonts-liberation \
    libappindicator3-1 \
    libasound2 \
    libatk-bridge2.0-0 \
    libatk1.0-0 \
    libcairo2 \
    libcups2 \
    libdbus-1-3 \
    libexpat1 \
    libfontconfig1 \
    libgbm1 \
    libgdk-pixbuf2.0-0 \
    libglib2.0-0 \
    libgtk-3-0 \
    libnspr4 \
    libnss3 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libx11-6 \
    libx11-xcb1 \
    libxcb1 \
    libxcomposite1 \
    libxcursor1 \
    libxdamage1 \
    libxext6 \
    libxfixes3 \
    libxi6 \
    libxrandr2 \
    libxrender1 \
    libxss1 \
    libxtst6 \
    lsb-release \
    xdg-utils \
    && rm -rf /var/lib/apt/lists/*

# Install Chrome
RUN wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add - \
    && echo "deb http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list \
    && apt-get update \
    && apt-get install -y google-chrome-stable \
    && rm -rf /var/lib/apt/lists/*

# Install ChromeDriver
RUN CHROME_VERSION=$(google-chrome --version | awk '{print $3}' | cut -d. -f1-3) \
    && CHROMEDRIVER_VERSION=$(curl -s "https://chromedriver.storage.googleapis.com/LATEST_RELEASE_${CHROME_VERSION}") \
    && wget -O /tmp/chromedriver.zip "https://chromedriver.storage.googleapis.com/${CHROMEDRIVER_VERSION}/chromedriver_linux64.zip" \
    && unzip /tmp/chromedriver.zip -d /usr/local/bin/ \
    && chmod +x /usr/local/bin/chromedriver \
    && rm /tmp/chromedriver.zip

# =============================================================================
# FIREFOX INSTALLATION
# =============================================================================
FROM base as firefox

# Install Firefox dependencies
RUN apt-get update && apt-get install -y \
    firefox-esr \
    && rm -rf /var/lib/apt/lists/*

# Install GeckoDriver
RUN GECKODRIVER_VERSION=$(curl -s "https://api.github.com/repos/mozilla/geckodriver/releases/latest" | grep -Po '"tag_name": "\K.*?(?=")') \
    && wget -O /tmp/geckodriver.tar.gz "https://github.com/mozilla/geckodriver/releases/download/${GECKODRIVER_VERSION}/geckodriver-${GECKODRIVER_VERSION}-linux64.tar.gz" \
    && tar -xzf /tmp/geckodriver.tar.gz -C /usr/local/bin/ \
    && chmod +x /usr/local/bin/geckodriver \
    && rm /tmp/geckodriver.tar.gz

# =============================================================================
# EDGE INSTALLATION
# =============================================================================
FROM base as edge

# Install Edge dependencies
RUN apt-get update && apt-get install -y \
    software-properties-common \
    apt-transport-https \
    ca-certificates \
    && wget -q https://packages.microsoft.com/keys/microsoft.asc -O- | apt-key add - \
    && echo "deb [arch=amd64] https://packages.microsoft.com/repos/edge stable main" > /etc/apt/sources.list.d/microsoft-edge.list \
    && apt-get update \
    && apt-get install -y microsoft-edge-stable \
    && rm -rf /var/lib/apt/lists/*

# Install EdgeDriver
RUN EDGE_VERSION=$(microsoft-edge --version | awk '{print $3}' | cut -d. -f1-3) \
    && EDGEDRIVER_VERSION=$(curl -s "https://msedgedriver.azureedge.net/LATEST_STABLE_${EDGE_VERSION}") \
    && wget -O /tmp/edgedriver.zip "https://msedgedriver.azureedge.net/${EDGEDRIVER_VERSION}/edgedriver_linux64.zip" \
    && unzip /tmp/edgedriver.zip -d /usr/local/bin/ \
    && chmod +x /usr/local/bin/msedgedriver \
    && rm /tmp/edgedriver.zip

# =============================================================================
# FINAL IMAGE
# =============================================================================
FROM chrome as final

# Set working directory
WORKDIR /app

# Copy requirements files
COPY requirements.txt requirements-dev.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p reports screenshots logs videos

# Set permissions
RUN chmod +x scripts/*.py

# Set environment variables for testing
ENV TEST_BROWSER=chrome \
    TEST_HEADLESS=true \
    TEST_WINDOW_SIZE=1920,1080 \
    TEST_IMPLICIT_WAIT=10 \
    TEST_PAGE_LOAD_TIMEOUT=30 \
    TEST_SCRIPT_TIMEOUT=30 \
    TEST_BASE_URL=http://localhost:3000 \
    TEST_SCREENSHOTS_DIR=screenshots \
    TEST_REPORTS_DIR=reports \
    TEST_LOGS_DIR=logs \
    TEST_VIDEO_DIR=videos \
    TEST_PARALLEL=false \
    TEST_MAX_WORKERS=4 \
    TEST_RETRY_COUNT=2 \
    TEST_DEBUG=false

# Expose ports (if needed for test application)
EXPOSE 3000 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import selenium; print('Selenium is available')" || exit 1

# Default command
CMD ["pytest", "e2e_tests", "-v", "--tb=short"]

# =============================================================================
# MULTI-BROWSER IMAGE
# =============================================================================
FROM base as multi-browser

# Install all browsers
RUN apt-get update && apt-get install -y \
    fonts-liberation \
    libappindicator3-1 \
    libasound2 \
    libatk-bridge2.0-0 \
    libatk1.0-0 \
    libcairo2 \
    libcups2 \
    libdbus-1-3 \
    libexpat1 \
    libfontconfig1 \
    libgbm1 \
    libgdk-pixbuf2.0-0 \
    libglib2.0-0 \
    libgtk-3-0 \
    libnspr4 \
    libnss3 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libx11-6 \
    libx11-xcb1 \
    libxcb1 \
    libxcomposite1 \
    libxcursor1 \
    libxdamage1 \
    libxext6 \
    libxfixes3 \
    libxi6 \
    libxrandr2 \
    libxrender1 \
    libxss1 \
    libxtst6 \
    lsb-release \
    xdg-utils \
    firefox-esr \
    software-properties-common \
    apt-transport-https \
    ca-certificates \
    && wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add - \
    && echo "deb http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list \
    && wget -q https://packages.microsoft.com/keys/microsoft.asc -O- | apt-key add - \
    && echo "deb [arch=amd64] https://packages.microsoft.com/repos/edge stable main" > /etc/apt/sources.list.d/microsoft-edge.list \
    && apt-get update \
    && apt-get install -y google-chrome-stable microsoft-edge-stable \
    && rm -rf /var/lib/apt/lists/*

# Install all drivers
RUN CHROME_VERSION=$(google-chrome --version | awk '{print $3}' | cut -d. -f1-3) \
    && CHROMEDRIVER_VERSION=$(curl -s "https://chromedriver.storage.googleapis.com/LATEST_RELEASE_${CHROME_VERSION}") \
    && wget -O /tmp/chromedriver.zip "https://chromedriver.storage.googleapis.com/${CHROMEDRIVER_VERSION}/chromedriver_linux64.zip" \
    && unzip /tmp/chromedriver.zip -d /usr/local/bin/ \
    && chmod +x /usr/local/bin/chromedriver \
    && rm /tmp/chromedriver.zip

RUN GECKODRIVER_VERSION=$(curl -s "https://api.github.com/repos/mozilla/geckodriver/releases/latest" | grep -Po '"tag_name": "\K.*?(?=")') \
    && wget -O /tmp/geckodriver.tar.gz "https://github.com/mozilla/geckodriver/releases/download/${GECKODRIVER_VERSION}/geckodriver-${GECKODRIVER_VERSION}-linux64.tar.gz" \
    && tar -xzf /tmp/geckodriver.tar.gz -C /usr/local/bin/ \
    && chmod +x /usr/local/bin/geckodriver \
    && rm /tmp/geckodriver.tar.gz

RUN EDGE_VERSION=$(microsoft-edge --version | awk '{print $3}' | cut -d. -f1-3) \
    && EDGEDRIVER_VERSION=$(curl -s "https://msedgedriver.azureedge.net/LATEST_STABLE_${EDGE_VERSION}") \
    && wget -O /tmp/edgedriver.zip "https://msedgedriver.azureedge.net/${EDGEDRIVER_VERSION}/edgedriver_linux64.zip" \
    && unzip /tmp/edgedriver.zip -d /usr/local/bin/ \
    && chmod +x /usr/local/bin/msedgedriver \
    && rm /tmp/edgedriver.zip

# Set working directory
WORKDIR /app

# Copy requirements files
COPY requirements.txt requirements-dev.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p reports screenshots logs videos

# Set permissions
RUN chmod +x scripts/*.py

# Set environment variables for testing
ENV TEST_BROWSER=chrome \
    TEST_HEADLESS=true \
    TEST_WINDOW_SIZE=1920,1080 \
    TEST_IMPLICIT_WAIT=10 \
    TEST_PAGE_LOAD_TIMEOUT=30 \
    TEST_SCRIPT_TIMEOUT=30 \
    TEST_BASE_URL=http://localhost:3000 \
    TEST_SCREENSHOTS_DIR=screenshots \
    TEST_REPORTS_DIR=reports \
    TEST_LOGS_DIR=logs \
    TEST_VIDEO_DIR=videos \
    TEST_PARALLEL=false \
    TEST_MAX_WORKERS=4 \
    TEST_RETRY_COUNT=2 \
    TEST_DEBUG=false

# Expose ports
EXPOSE 3000 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import selenium; print('Selenium is available')" || exit 1

# Default command
CMD ["pytest", "e2e_tests", "-v", "--tb=short"]

# =============================================================================
# DEVELOPMENT IMAGE
# =============================================================================
FROM final as development

# Install development dependencies
RUN pip install --no-cache-dir -r requirements-dev.txt

# Install additional development tools
RUN apt-get update && apt-get install -y \
    vim \
    nano \
    git \
    htop \
    tree \
    && rm -rf /var/lib/apt/lists/*

# Set environment variables for development
ENV TEST_DEBUG=true \
    TEST_HEADLESS=false

# Default command for development
CMD ["bash"]

# =============================================================================
# CI IMAGE
# =============================================================================
FROM final as ci

# Set environment variables for CI
ENV TEST_HEADLESS=true \
    TEST_PARALLEL=true \
    TEST_MAX_WORKERS=4 \
    TEST_RETRY_COUNT=3

# Install CI-specific dependencies
RUN pip install --no-cache-dir \
    pytest-html \
    pytest-xdist \
    pytest-rerunfailures \
    allure-pytest

# Default command for CI
CMD ["pytest", "e2e_tests", "-v", "--tb=short", "--html=reports/report.html", "--self-contained-html", "-n", "4", "--reruns", "3"]

# =============================================================================
# PERFORMANCE IMAGE
# =============================================================================
FROM final as performance

# Install performance testing dependencies
RUN pip install --no-cache-dir \
    locust \
    pytest-benchmark \
    memory-profiler \
    psutil

# Set environment variables for performance testing
ENV TEST_HEADLESS=true \
    TEST_PARALLEL=true \
    TEST_MAX_WORKERS=8

# Default command for performance testing
CMD ["pytest", "e2e_tests", "-v", "--tb=short", "-m", "performance", "-n", "8"]

# =============================================================================
# SECURITY IMAGE
# =============================================================================
FROM final as security

# Install security testing dependencies
RUN pip install --no-cache-dir \
    bandit \
    safety \
    semgrep

# Set environment variables for security testing
ENV TEST_HEADLESS=true \
    TEST_DEBUG=false

# Default command for security testing
CMD ["pytest", "e2e_tests", "-v", "--tb=short", "-m", "security"]

# =============================================================================
# DOCKER COMPOSE OVERRIDE
# =============================================================================
# This section is for docker-compose override files
# You can create docker-compose.override.yml to customize the build

# Example usage:
# docker build --target chrome -t python-selenium-tests:chrome .
# docker build --target firefox -t python-selenium-tests:firefox .
# docker build --target edge -t python-selenium-tests:edge .
# docker build --target multi-browser -t python-selenium-tests:multi .
# docker build --target development -t python-selenium-tests:dev .
# docker build --target ci -t python-selenium-tests:ci .
# docker build --target performance -t python-selenium-tests:perf .
# docker build --target security -t python-selenium-tests:sec .