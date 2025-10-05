# Ultimate Playwright Enterprise Framework Dockerfile
# Multi-stage build for optimized production image

# =============================================================================
# STAGE 1: Base Image with Node.js and System Dependencies
# =============================================================================
FROM node:20-bullseye-slim AS base

# Set environment variables
ENV NODE_ENV=production
ENV DEBIAN_FRONTEND=noninteractive
ENV PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1
ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright

# Install system dependencies
RUN apt-get update && apt-get install -y \
    # Essential tools
    curl \
    wget \
    git \
    unzip \
    # Build tools
    build-essential \
    python3 \
    python3-pip \
    # Graphics and fonts
    libnss3 \
    libatk-bridge2.0-0 \
    libdrm2 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxrandr2 \
    libgbm1 \
    libxss1 \
    libasound2 \
    # Fonts
    fonts-liberation \
    fonts-noto-color-emoji \
    fonts-noto-cjk \
    # Additional dependencies
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# =============================================================================
# STAGE 2: Development Dependencies
# =============================================================================
FROM base AS development

# Set working directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Install all dependencies (including dev dependencies)
RUN npm ci --include=dev

# Install Playwright browsers
RUN npx playwright install --with-deps

# Copy source code
COPY . .

# Create necessary directories
RUN mkdir -p reports/{html,json,allure,screenshots,videos,performance,security,coverage,combined,logs}

# Set permissions
RUN chmod -R 755 reports/

# Expose ports
EXPOSE 3000 9323 9090

# Development command
CMD ["npm", "run", "test:headed"]

# =============================================================================
# STAGE 3: Production Dependencies
# =============================================================================
FROM base AS production

# Set working directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Install production dependencies only
RUN npm ci --only=production && npm cache clean --force

# Install Playwright browsers
RUN npx playwright install --with-deps chromium firefox webkit

# Copy source code
COPY . .

# Create necessary directories
RUN mkdir -p reports/{html,json,allure,screenshots,videos,performance,security,coverage,combined,logs}

# Set permissions
RUN chmod -R 755 reports/

# Create non-root user for security
RUN groupadd -r playwright && useradd -r -g playwright -G audio,video playwright \
    && mkdir -p /home/playwright/Downloads \
    && chown -R playwright:playwright /home/playwright \
    && chown -R playwright:playwright /app

# Switch to non-root user
USER playwright

# Expose ports
EXPOSE 3000 9323 9090

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:3000/health || exit 1

# Production command
CMD ["npm", "run", "test"]

# =============================================================================
# STAGE 4: Testing Image
# =============================================================================
FROM base AS testing

# Set working directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Install all dependencies
RUN npm ci

# Install Playwright browsers with dependencies
RUN npx playwright install --with-deps

# Copy source code
COPY . .

# Create necessary directories
RUN mkdir -p reports/{html,json,allure,screenshots,videos,performance,security,coverage,combined,logs}

# Set permissions
RUN chmod -R 755 reports/

# Create test user
RUN groupadd -r testuser && useradd -r -g testuser testuser \
    && mkdir -p /home/testuser/Downloads \
    && chown -R testuser:testuser /home/testuser \
    && chown -R testuser:testuser /app

# Switch to test user
USER testuser

# Set environment variables for testing
ENV NODE_ENV=test
ENV HEADLESS=true
ENV WORKERS=4

# Testing command
CMD ["npm", "run", "test:ci"]

# =============================================================================
# STAGE 5: CI/CD Image
# =============================================================================
FROM base AS ci

# Set working directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci

# Install Playwright browsers
RUN npx playwright install --with-deps

# Copy source code
COPY . .

# Create necessary directories
RUN mkdir -p reports/{html,json,allure,screenshots,videos,performance,security,coverage,combined,logs}

# Set permissions
RUN chmod -R 755 reports/

# Set environment variables for CI
ENV CI=true
ENV NODE_ENV=test
ENV HEADLESS=true
ENV WORKERS=4
ENV RETRIES=2

# CI command
CMD ["npm", "run", "test:ci"]

# =============================================================================
# STAGE 6: Performance Testing Image
# =============================================================================
FROM base AS performance

# Set working directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci

# Install Playwright browsers
RUN npx playwright install --with-deps chromium

# Install additional performance tools
RUN apt-get update && apt-get install -y \
    htop \
    iotop \
    sysstat \
    && rm -rf /var/lib/apt/lists/*

# Copy source code
COPY . .

# Create necessary directories
RUN mkdir -p reports/{performance,allure,logs}

# Set permissions
RUN chmod -R 755 reports/

# Set environment variables for performance testing
ENV NODE_ENV=test
ENV HEADLESS=true
ENV PERFORMANCE_MONITORING=true

# Performance testing command
CMD ["npm", "run", "test:performance"]

# =============================================================================
# STAGE 7: Security Testing Image
# =============================================================================
FROM base AS security

# Set working directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci

# Install Playwright browsers
RUN npx playwright install --with-deps chromium

# Install security tools
RUN apt-get update && apt-get install -y \
    nmap \
    nikto \
    sqlmap \
    && rm -rf /var/lib/apt/lists/*

# Copy source code
COPY . .

# Create necessary directories
RUN mkdir -p reports/{security,allure,logs}

# Set permissions
RUN chmod -R 755 reports/

# Set environment variables for security testing
ENV NODE_ENV=test
ENV HEADLESS=true
ENV SECURITY_SCANNING=true

# Security testing command
CMD ["npm", "run", "test:security"]

# =============================================================================
# STAGE 8: Multi-Architecture Image
# =============================================================================
FROM base AS multi-arch

# Set working directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci

# Install Playwright browsers
RUN npx playwright install --with-deps

# Copy source code
COPY . .

# Create necessary directories
RUN mkdir -p reports/{html,json,allure,screenshots,videos,performance,security,coverage,combined,logs}

# Set permissions
RUN chmod -R 755 reports/

# Create non-root user
RUN groupadd -r playwright && useradd -r -g playwright playwright \
    && chown -R playwright:playwright /app

# Switch to non-root user
USER playwright

# Expose ports
EXPOSE 3000 9323 9090

# Multi-architecture command
CMD ["npm", "run", "test"]

# =============================================================================
# METADATA AND LABELS
# =============================================================================
LABEL maintainer="Ultimate Playwright Enterprise Framework Team"
LABEL version="1.0.0"
LABEL description="Ultimate Playwright Enterprise Framework for comprehensive test automation"
LABEL org.opencontainers.image.title="Ultimate Playwright Enterprise Framework"
LABEL org.opencontainers.image.description="Enterprise-grade test automation framework with Playwright"
LABEL org.opencontainers.image.version="1.0.0"
LABEL org.opencontainers.image.authors="Ultimate Playwright Team"
LABEL org.opencontainers.image.url="https://github.com/your-org/ultimate-playwright-enterprise-framework"
LABEL org.opencontainers.image.documentation="https://github.com/your-org/ultimate-playwright-enterprise-framework/blob/main/README.md"
LABEL org.opencontainers.image.source="https://github.com/your-org/ultimate-playwright-enterprise-framework"
LABEL org.opencontainers.image.licenses="MIT"
