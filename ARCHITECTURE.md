# NEO Framework - New Architecture

## [BUILD] Hybrid Architecture Overview

NEO Framework now uses a **hybrid architecture** combining local services for AI and generation with Docker services for parsing and test execution.

## [STATS] Architecture Diagram

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   NEO-Parser    │    │    NEO-Core     │    │ NEO-Generator   │
│    (Docker)     │───▶│   (Local)    │───▶│   (Local)    │
│                 │    │                 │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       ▼
         │                       │              ┌─────────────────┐
         │                       │              │  white_rabbit/  │
         │                       │              │   (Generation)   │
         │                       │              └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  Selenium Hub   │    │  AI Assistant   │    │   pytest +      │
│    (Docker)     │    │   (Доступен)    │    │  Selenium Hub   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## [START] Service Distribution

### Local Services (AI & Generation)
- **NEO-Core** (localhost:8000) - AI analysis and test planning
- **NEO-Generator** (localhost:8002) - Framework generation

### Docker Services (Parsing & Execution)
- **NEO-Parser** (localhost:8001) - Website parsing
- **Selenium Hub** (localhost:4444) - Test execution
- **Chrome Node** - Browser automation
- **Allure** (localhost:5050) - Test reporting
- **Redis** (localhost:6379) - Caching

## [TARGET] Benefits

### [OK] Advantages
- **AI Assistant Access** - Direct access to local services for debugging
- **Fast Development** - Quick iteration on AI and generation logic
- **Flexible Configuration** - Easy to modify local service settings
- **Isolated Testing** - Tests run in controlled Docker environment
- **Resource Efficiency** - Only heavy services run in containers

### [FIX] Development Workflow
1. **Local Development** - Work on AI and generation locally
2. **Docker Testing** - Run parsing and execution in containers
3. **Hybrid Debugging** - Debug both local and containerized services
4. **Production Ready** - Easy to containerize for production

## [INFO] Quick Start

### 1. Install Dependencies
```bash
pip install -r local_requirements.txt
```

### 2. Start All Services
```bash
python start_neo_system.py
```

### 3. Run Workflow
```bash
python follow_the_white_rabbit.py
```

### 4. Check Health
```bash
python quick_health_check.py
```

## [UPDATE] Migration from Old Architecture

### What Changed
- **NEO-Core** and **NEO-Generator** moved to `local_services/`
- **NEO-Runner** and **NEO-CI** removed (replaced by direct pytest execution)
- **Docker Compose** simplified to only essential services
- **Test Execution** now uses Selenium Hub directly

### What Stayed the Same
- **NEO-Parser** remains in Docker
- **Selenium Hub** and **Allure** remain in Docker
- **Workflow** (`follow_the_white_rabbit.py`) remains the same
- **Generated Frameworks** still go to `white_rabbit/`

## [TOOL] Development Commands

### Start Individual Services
```bash
# Local services
cd local_services/neo-core && python -m uvicorn main:app --reload --port 8000
cd local_services/neo-generator && python -m uvicorn main:app --reload --port 8002

# Docker services
docker-compose up -d
```

### Debug Services
```bash
# Check local services
curl http://localhost:8000/health
curl http://localhost:8002/health

# Check Docker services
curl http://localhost:8001/health
curl http://localhost:4444/wd/hub/status
curl http://localhost:5050/
```

### Stop Services
```bash
# Stop Docker services
docker-compose down

# Stop local services
# Press Ctrl+C in the terminal running start_neo_system.py
```

## 📁 Directory Structure

```
NEO/
├── local_services/           # Local services
│   ├── neo-core/            # AI analysis service
│   ├── neo-generator/       # Framework generation service
│   ├── requirements.txt     # Local dependencies
│   └── start_local.py       # Local services launcher
├── white_rabbit/            # Generated frameworks
├── docker-compose.yml       # Docker services only
├── start_neo_system.py      # Complete system launcher
├── follow_the_white_rabbit.py # Main workflow
└── quick_health_check.py    # Health monitoring
```

## [SUCCESS] Ready to Use!

The new architecture provides the best of both worlds:
- **Local development** for AI and generation
- **Containerized execution** for parsing and testing
- **Easy debugging** and configuration
- **Production-ready** deployment options
