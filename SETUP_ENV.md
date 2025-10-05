# Environment Setup Guide

## Quick Setup

1. **Copy the example file:**
   ```bash
   cp env.example .env
   ```

2. **Edit the .env file and configure:**
   ```bash
   # Development settings (already configured)
   DEBUG=true
   DEV_MODE=true

   # Optional: Only if you plan to use external integrations
   # GITHUB_TOKEN=your_github_token_here
   # GITLAB_TOKEN=your_gitlab_token_here
   # SLACK_WEBHOOK_URL=your_slack_webhook_url

   # Note: OPENAI_API_KEY and JWT_SECRET_KEY are NOT needed
   ```

## Key Configuration

### Required Settings
- **None** - All settings are optional for basic operation

### Optional Settings (for external integrations)
- `GITHUB_TOKEN` - For GitHub API integration
- `GITLAB_TOKEN` - For GitLab API integration
- `SLACK_WEBHOOK_URL` - For Slack notifications

### Not Used (legacy configuration)
- `OPENAI_API_KEY` - **NOT USED** (removed OpenAI dependency)
- `JWT_SECRET_KEY` - **NOT USED** (no authentication implemented)
- `SMTP_*` settings - **NOT IMPLEMENTED** (email functionality not active)

### Service Ports (Default)
- NEO-Core: 8000
- NEO-Parser: 8001
- NEO-Generator: 8002
- NEO-Runner: 8003
- Selenium Hub: 4444
- Allure: 5050

### Development vs Production

**Development (.env):**
```bash
DEBUG=true
DEV_MODE=true
LOG_LEVEL=DEBUG
SSL_ENABLED=false
```

**Production (.env):**
```bash
DEBUG=false
DEV_MODE=false
LOG_LEVEL=INFO
SSL_ENABLED=true
JWT_SECRET_KEY=your-secure-production-key
```

## Security Notes

- Never commit `.env` file to version control
- Use strong JWT_SECRET_KEY in production
- Keep API keys secure
- Use environment-specific configurations

## Validation

After setup, verify configuration:
```bash
python scripts/system/quick_health_check.py
```

This will check if all services can start with your configuration.
