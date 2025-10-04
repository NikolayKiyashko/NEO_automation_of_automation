# NEO Framework - Environment Variables Setup Guide

This guide explains how to configure environment variables for all NEO Framework services.

## [INFO] Overview

NEO Framework uses environment variables for configuration across all services. Each service has its own `.env.example` file with specific settings, plus a global `env.example` file with shared configurations.

## [START] Quick Start

1. **Copy the example files:**
   ```bash
   # Global configuration
   cp env.example .env
   
   # Service-specific configurations
   cp neo-core/env.example neo-core/.env
   cp neo-parser/env.example neo-parser/.env
   cp neo-generator/env.example neo-generator/.env
   cp neo-runner/env.example neo-runner/.env
   cp neo-ci/env.example neo-ci/.env
   cp neo-crawler/env.example neo-crawler/.env
   ```

2. **Edit the configuration files:**
   - Update API keys and credentials
   - Configure service URLs
   - Set database connections
   - Adjust performance settings

3. **Start the services:**
   ```bash
   docker-compose up -d
   ```

## [FIX] Global Configuration (`env.example`)

The global configuration file contains settings shared across all services:

### Core Settings
- `NEO_ENVIRONMENT` - Environment type (development, staging, production)
- `NEO_VERSION` - Framework version
- `NEO_DEBUG` - Debug mode
- `NEO_LOG_LEVEL` - Logging level

### API Keys & Credentials
- `OPENAI_API_KEY` - **REQUIRED** for AI analysis
- `GITHUB_TOKEN` - For CI/CD integrations
- `FIGMA_TOKEN` - For design system analysis
- `SLACK_WEBHOOK_URL` - For notifications

### Service URLs
- `NEO_CORE_URL` - NEO-Core service URL
- `NEO_PARSER_URL` - NEO-Parser service URL
- `NEO_GENERATOR_URL` - NEO-Generator service URL
- `NEO_RUNNER_URL` - NEO-Runner service URL
- `NEO_CI_URL` - NEO-CI service URL
- `NEO_CRAWLER_URL` - NEO-Crawler service URL

### Database Settings
- `DATABASE_URL` - Main database connection
- `REDIS_URL` - Redis cache connection
- `MONGODB_URL` - MongoDB connection

### Security Settings
- `SECRET_KEY` - Application secret key
- `JWT_SECRET` - JWT token secret
- `ENCRYPTION_KEY` - Data encryption key

## [BUILD] Service-Specific Configurations

### NEO-Core (`neo-core/env.example`)

**AI & OpenAI Settings:**
- `OPENAI_API_KEY` - **REQUIRED** for AI analysis
- `OPENAI_MODEL` - AI model to use (default: gpt-3.5-turbo)
- `OPENAI_TEMPERATURE` - AI creativity level (0.0-1.0)
- `OPENAI_MAX_TOKENS` - Maximum tokens per request

**Analysis Settings:**
- `ANALYSIS_TIMEOUT` - Analysis timeout in seconds
- `ANALYSIS_RETRIES` - Number of retry attempts
- `ANALYSIS_CACHE_TTL` - Cache time-to-live

### NEO-Parser (`neo-parser/env.example`)

**Parsing Settings:**
- `PARSER_TIMEOUT` - Parsing timeout
- `PARSER_RETRIES` - Retry attempts
- `EXTRACT_FORMS` - Extract form elements
- `EXTRACT_ELEMENTS` - Extract interactive elements
- `EXTRACT_LINKS` - Extract links

**Stealth Settings:**
- `STEALTH_MODE` - Enable stealth mode
- `USER_AGENT_ROTATION` - Rotate user agents
- `BROWSER_HEADLESS` - Run browser in headless mode

**Proxy Settings:**
- `USE_PROXY` - Enable proxy usage
- `PROXY_URL` - Proxy server URL
- `PROXY_USERNAME` - Proxy username
- `PROXY_PASSWORD` - Proxy password

### NEO-Generator (`neo-generator/env.example`)

**Generation Settings:**
- `GENERATOR_QUALITY` - Code quality level (low, medium, high)
- `GENERATOR_INCLUDE_COMMENTS` - Include code comments
- `GENERATOR_GENERATE_PAGE_OBJECTS` - Generate Page Object Model

**Framework Settings:**
- `SUPPORTED_FRAMEWORKS` - Supported test frameworks
- `JEST_ENABLED` - Enable Jest support
- `PLAYWRIGHT_ENABLED` - Enable Playwright support
- `PYTEST_ENABLED` - Enable Pytest support
- `SELENIUM_ENABLED` - Enable Selenium support

**Template Settings:**
- `TEMPLATE_PATH` - Path to template files
- `OUTPUT_PATH` - Output directory for generated tests
- `OUTPUT_FORMAT` - Output format (directory, zip, tar)

### NEO-Runner (`neo-runner/env.example`)

**Test Execution Settings:**
- `TEST_TIMEOUT` - Test execution timeout
- `TEST_RETRIES` - Retry failed tests
- `TEST_PARALLEL_WORKERS` - Number of parallel workers
- `TEST_HEADLESS_MODE` - Run tests in headless mode

**Browser Settings:**
- `SUPPORTED_BROWSERS` - Supported browsers
- `CHROME_ENABLED` - Enable Chrome
- `FIREFOX_ENABLED` - Enable Firefox
- `SAFARI_ENABLED` - Enable Safari
- `EDGE_ENABLED` - Enable Edge

**Reporting Settings:**
- `GENERATE_REPORTS` - Generate test reports
- `REPORT_FORMAT` - Report formats (html, json, xml)
- `SCREENSHOT_ON_FAILURE` - Take screenshots on failure
- `VIDEO_RECORDING` - Record test videos

### NEO-CI (`neo-ci/env.example`)

**CI/CD Settings:**
- `CI_ENABLED` - Enable CI/CD
- `CI_AUTO_DEPLOY` - Enable auto-deployment
- `CI_NOTIFICATION_ENABLED` - Enable notifications
- `CI_REPORT_FORMAT` - Report formats

**Git Integrations:**
- `GITHUB_ENABLED` - Enable GitHub integration
- `GITHUB_TOKEN` - GitHub API token
- `GITHUB_WEBHOOK_SECRET` - Webhook secret
- `GITLAB_ENABLED` - Enable GitLab integration
- `BITBUCKET_ENABLED` - Enable Bitbucket integration

**Notification Settings:**
- `SLACK_ENABLED` - Enable Slack notifications
- `SLACK_WEBHOOK_URL` - Slack webhook URL
- `EMAIL_ENABLED` - Enable email notifications
- `SMTP_HOST` - SMTP server host
- `SMTP_USERNAME` - SMTP username
- `SMTP_PASSWORD` - SMTP password

### NEO-Crawler (`neo-crawler/env.example`)

**Crawling Settings:**
- `CRAWLER_MAX_PAGES` - Maximum pages to crawl
- `CRAWLER_DELAY_MIN` - Minimum delay between requests
- `CRAWLER_DELAY_MAX` - Maximum delay between requests
- `CRAWLER_STEALTH_MODE` - Enable stealth mode
- `CRAWLER_FOLLOW_EXTERNAL` - Follow external links

**Stealth Settings:**
- `STEALTH_MODE` - Enable stealth mode
- `USER_AGENT_ROTATION` - Rotate user agents
- `BROWSER_HEADLESS` - Run browser in headless mode

**Data Extraction Settings:**
- `EXTRACT_FORMS` - Extract form elements
- `EXTRACT_ELEMENTS` - Extract interactive elements
- `EXTRACT_LINKS` - Extract links
- `EXTRACT_IMAGES` - Extract images
- `EXTRACT_METADATA` - Extract metadata

## 🔐 Security Configuration

### Required Secrets

1. **OpenAI API Key** (Required for NEO-Core):
   ```bash
   OPENAI_API_KEY=sk-your-openai-api-key-here
   ```

2. **Application Secret Key**:
   ```bash
   SECRET_KEY=your-secret-key-change-in-production
   JWT_SECRET=your-jwt-secret-key
   ENCRYPTION_KEY=your-encryption-key-32-chars
   ```

3. **Database Credentials**:
   ```bash
   DATABASE_URL=sqlite:///./data/neo_framework.db
   REDIS_URL=redis://localhost:6379
   ```

### Optional Integrations

1. **GitHub Integration**:
   ```bash
   GITHUB_TOKEN=ghp_your-github-token-here
   GITHUB_WEBHOOK_SECRET=your-webhook-secret
   ```

2. **Slack Notifications**:
   ```bash
   SLACK_WEBHOOK_URL=https://hooks.slack.com/services/YOUR/SLACK/WEBHOOK
   SLACK_TOKEN=xoxb-your-slack-token
   ```

3. **Email Notifications**:
   ```bash
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   SMTP_USERNAME=your-email@gmail.com
   SMTP_PASSWORD=your-app-password
   ```

## [DOCKER] Docker Configuration

The `docker-compose.yml` file automatically loads environment variables from:
1. Global `env.example` file
2. Service-specific `env.example` files
3. System environment variables

### Environment Variable Priority:
1. System environment variables (highest priority)
2. Service-specific `.env` files
3. Global `.env` file
4. Default values in `env.example` files (lowest priority)

## [STATS] Monitoring & Observability

### Prometheus Metrics
Each service exposes metrics on a different port:
- NEO-Core: `9090`
- NEO-Parser: `9091`
- NEO-Generator: `9092`
- NEO-Runner: `9093`
- NEO-CI: `9094`
- NEO-Crawler: `9095`

### Health Checks
All services include health check endpoints:
- `/health` - Basic health check
- `/ready` - Readiness check
- `/live` - Liveness check

## [FIX] Development vs Production

### Development Environment
```bash
NEO_ENVIRONMENT=development
NEO_DEBUG=true
NEO_LOG_LEVEL=DEBUG
```

### Production Environment
```bash
NEO_ENVIRONMENT=production
NEO_DEBUG=false
NEO_LOG_LEVEL=INFO
```

## 🚨 Troubleshooting

### Common Issues

1. **OpenAI API Key Missing**:
   ```
   Error: OpenAI API key not found
   Solution: Set OPENAI_API_KEY in your .env file
   ```

2. **Service Connection Failed**:
   ```
   Error: Connection refused
   Solution: Check service URLs and ensure services are running
   ```

3. **Database Connection Failed**:
   ```
   Error: Database connection failed
   Solution: Check DATABASE_URL and ensure database is running
   ```

4. **Permission Denied**:
   ```
   Error: Permission denied
   Solution: Check file permissions and Docker volume mounts
   ```

### Debug Mode

Enable debug mode for detailed logging:
```bash
NEO_DEBUG=true
NEO_LOG_LEVEL=DEBUG
```

## 📝 Best Practices

1. **Never commit `.env` files** - Add them to `.gitignore`
2. **Use strong secrets** - Generate random, complex keys
3. **Rotate credentials regularly** - Update API keys and passwords
4. **Use different configs** - Separate dev, staging, and production
5. **Monitor logs** - Check service logs for configuration issues
6. **Test configurations** - Validate settings before deployment

## [UPDATE] Environment Variable Updates

To update environment variables:

1. **Edit the `.env` files**
2. **Restart the services**:
   ```bash
   docker-compose down
   docker-compose up -d
   ```
3. **Verify the changes**:
   ```bash
   docker-compose logs neo-core
   ```

## 📚 Additional Resources

- [Docker Compose Environment Variables](https://docs.docker.com/compose/environment-variables/)
- [FastAPI Configuration](https://fastapi.tiangolo.com/advanced/settings/)
- [OpenAI API Documentation](https://platform.openai.com/docs/api-reference)
- [Selenium Configuration](https://selenium-python.readthedocs.io/installation.html)
