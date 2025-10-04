# NEO-Core Scripts

Scripts specific to NEO-Core service (AI analysis and orchestration).

## 📋 Available Scripts

*No scripts currently available in this directory.*

## 🔧 Service Information

**NEO-Core** is the central orchestration service that provides:
- AI-powered analysis and recommendations
- Project configuration management
- Service orchestration and health monitoring
- Advanced prompt integration system
- Input data validation and preprocessing

## 🚀 Service Details

- **Port**: 8000
- **Type**: Local service
- **Technology**: FastAPI + Python
- **AI Logic**: Local AI implementation (no external API required)

## 📁 Related Files

Main service files are located in:
- `local_services/neo-core/` - Main service implementation
- `scripts/system/` - System management scripts

## 🔧 Development

To work with NEO-Core:
1. Start the service: `python scripts/system/start_local.py`
2. Check health: `python scripts/system/quick_health_check.py`
3. Access API: `http://localhost:8000`

## 📝 Adding Scripts

When adding NEO-Core specific scripts:
1. Place them in this directory
2. Update this README
3. Ensure proper imports and paths
4. Test from project root directory
