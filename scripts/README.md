# NEO Framework Scripts

This directory contains all executable scripts organized by service and purpose.

## 📁 Directory Structure

### `system/`
System-wide scripts for managing the entire NEO Framework:
- `start_neo_system.py` - Start all NEO services (local + Docker)
- `quick_health_check.py` - Check health of all services
- `start_local.py` - Start local services only

### `neo-core/`
Scripts specific to NEO-Core service (AI analysis and orchestration):
- Core service management scripts
- AI analysis utilities
- Orchestration helpers

### `neo-generator/`
Scripts specific to NEO-Generator service (framework generation):
- Framework generation utilities
- Template management scripts
- Code generation helpers

### `neo-parser/`
Scripts specific to NEO-Parser service (website parsing):
- Parsing utilities
- Web scraping helpers
- Element extraction tools

### `testing/`
Testing and validation scripts:
- `test_*.py` - Various test scripts for validation
- Integration test utilities
- Performance testing scripts

### `utilities/`
General utility scripts:
- `add_security_middleware.py` - Add security middleware to services
- `disable_security_middleware.py` - Disable security middleware
- `documentation_integration_system.py` - Documentation utilities
- `prompt_integration_system.py` - Prompt management utilities

## 🚀 Quick Start

### Start the entire system:
```bash
python scripts/system/start_neo_system.py
```

### Check service health:
```bash
python scripts/system/quick_health_check.py
```

### Start only local services:
```bash
python scripts/system/start_local.py
```

## 📝 Usage Notes

- All scripts maintain their original functionality
- Import paths have been updated to work from the new locations
- Scripts can be run from the project root directory
- Use relative paths when calling scripts from other locations

## 🔧 Maintenance

When adding new scripts:
1. Place them in the appropriate service directory
2. Update import paths if necessary
3. Add documentation to this README
4. Test the script from the project root
