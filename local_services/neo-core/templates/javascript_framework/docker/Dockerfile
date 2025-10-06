# Ultimate Playwright Enterprise Framework Dockerfile
# Multi-stage build optimized for CI/CD and different test types

# =============================================================================
# STAGE 1: Base Image with Node.js and System Dependencies
# =============================================================================
FROM node:20-bullseye-slim AS base

# Set environment variables
ENV NODE_ENV=production
ENV DEBIAN_FRONTEND=noninteractive
ENV PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1
ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright

# Install system dependencies required for Playwright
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
    # Graphics and fonts for browser rendering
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
    # Fonts for consistent rendering
    fonts-liberation \
    fonts-noto-color-emoji \
    fonts-noto-cjk \
    # Additional dependencies
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# =============================================================================
# STAGE 2: Dependencies Installation
# =============================================================================
FROM base AS dependencies

# Set working directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --include=dev

# =============================================================================
# STAGE 3: Testing Image (Main image for running tests)
# =============================================================================
FROM dependencies AS testing

# Install Playwright browsers with system dependencies
RUN npx playwright install --with-deps chromium firefox webkit

# Copy source code
COPY . .

# Create necessary directories for reports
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

# Set environment variables for testing
ENV NODE_ENV=test
ENV HEADLESS=true
ENV WORKERS=4

# Expose ports for reporting
EXPOSE 9323

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:9323 || exit 1

# Default command for testing
CMD ["npm", "run", "test"]

# =============================================================================
# STAGE 4: Performance Testing Image
# =============================================================================
FROM testing AS performance

# Install additional performance monitoring tools
USER root
RUN apt-get update && apt-get install -y \
    htop \
    iotop \
    sysstat \
    && rm -rf /var/lib/apt/lists/*

# Switch back to playwright user
USER playwright

# Set environment variables for performance testing
ENV PERFORMANCE_MONITORING=true
ENV WORKERS=2

# Performance testing command
CMD ["npm", "run", "test:performance"]

# =============================================================================
# STAGE 5: Security Testing Image
# =============================================================================
FROM testing AS security

# Install security testing tools
USER root
RUN apt-get update && apt-get install -y \
    nmap \
    nikto \
    && rm -rf /var/lib/apt/lists/*

# Switch back to playwright user
USER playwright

# Set environment variables for security testing
ENV SECURITY_SCANNING=true
ENV WORKERS=1

# Security testing command
CMD ["npm", "run", "test:security"]

# =============================================================================
# STAGE 6: CI/CD Image
# =============================================================================
FROM testing AS ci

# Set environment variables for CI
ENV CI=true
ENV NODE_ENV=test
ENV HEADLESS=true
ENV WORKERS=4
ENV RETRIES=2

# CI command
CMD ["npm", "run", "test:ci"]

# =============================================================================
# STAGE 7: Development Image
# =============================================================================
FROM dependencies AS development

# Install Playwright browsers
RUN npx playwright install --with-deps

# Copy source code
COPY . .

# Create necessary directories
RUN mkdir -p reports/{html,json,allure,screenshots,videos,performance,security,coverage,combined,logs}

# Set permissions
RUN chmod -R 755 reports/

# Create development user
RUN groupadd -r dev && useradd -r -g dev dev \
    && chown -R dev:dev /app

# Switch to development user
USER dev

# Set environment variables for development
ENV NODE_ENV=development
ENV HEADLESS=false

# Expose ports for development
EXPOSE 3000 9323

# Development command
CMD ["npm", "run", "test:headed"]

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