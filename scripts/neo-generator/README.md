# NEO-Generator Scripts

Scripts specific to NEO-Generator service (framework generation).

## 📋 Available Scripts

*No scripts currently available in this directory.*

## 🔧 Service Information

**NEO-Generator** is the intelligent test generation service that provides:
- Multi-framework test generation (Python, JavaScript)
- Page Object Model (POM) support
- Advanced locator strategies
- Test data generation with Faker
- CI/CD integration templates
- Enterprise framework generation with 54+ templates

## 🚀 Service Details

- **Port**: 8002
- **Type**: Local service
- **Technology**: FastAPI + Python + Jinja2
- **Templates**: 54+ framework templates

## 📁 Related Files

Main service files are located in:
- `local_services/neo-generator/` - Main service implementation
- `scripts/system/` - System management scripts

## 🔧 Development

To work with NEO-Generator:
1. Start the service: `python scripts/system/start_local.py`
2. Check health: `python scripts/system/quick_health_check.py`
3. Access API: `http://localhost:8002`

## 📝 Adding Scripts

When adding NEO-Generator specific scripts:
1. Place them in this directory
2. Update this README
3. Ensure proper imports and paths
4. Test from project root directory
