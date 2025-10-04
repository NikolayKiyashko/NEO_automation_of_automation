# System Scripts

Scripts for managing the entire NEO Framework system.

## 📋 Available Scripts

### `start_neo_system.py`
**Purpose**: Start the complete NEO Framework system (local services + Docker services)

**Usage**:
```bash
python scripts/system/start_neo_system.py
```

**Features**:
- Starts local NEO-Core and NEO-Generator services
- Launches Docker services (NEO-Parser, Selenium Hub, Allure, Redis)
- Provides health monitoring
- Handles service dependencies

### `quick_health_check.py`
**Purpose**: Quick health check of all NEO Framework services

**Usage**:
```bash
python scripts/system/quick_health_check.py
```

**Features**:
- Checks local services (NEO-Core, NEO-Generator)
- Checks Docker services (NEO-Parser, Selenium Hub, Allure)
- Provides detailed health status
- Shows service URLs and ports

### `start_local.py`
**Purpose**: Start only local services (NEO-Core and NEO-Generator)

**Usage**:
```bash
python scripts/system/start_local.py
```

**Features**:
- Starts NEO-Core on port 8000
- Starts NEO-Generator on port 8002
- Uses uvicorn for local development
- Provides reload functionality

## 🔧 Service Ports

| Service | Port | Type | Description |
|---------|------|------|-------------|
| NEO-Core | 8000 | Local | AI analysis and orchestration |
| NEO-Parser | 8001 | Docker | Website parsing service |
| NEO-Generator | 8002 | Local | Framework generation service |
| Selenium Hub | 4444 | Docker | Test execution hub |
| Allure | 5050 | Docker | Test reporting |

## 🚀 Quick Start

1. **Start everything**:
   ```bash
   python scripts/system/start_neo_system.py
   ```

2. **Check health**:
   ```bash
   python scripts/system/quick_health_check.py
   ```

3. **Start only local services**:
   ```bash
   python scripts/system/start_local.py
   ```

## 🐛 Troubleshooting

### Services not starting:
- Check if ports are available
- Ensure Docker is running
- Check service dependencies

### Health check failures:
- Verify service URLs
- Check Docker container status
- Review service logs

### Local services issues:
- Check Python virtual environment
- Verify dependencies are installed
- Check for port conflicts
