# Migration Guide: v1.0 → v2.0

## Overview

NEO Framework v2.0 introduces a **unified architecture** where Core service directly generates frameworks, eliminating the Generator service. This guide helps you migrate from v1.0 to v2.0.

## Breaking Changes

### 1. Generator Service Deprecated
- **OLD**: Generator service handles framework generation
- **NEW**: Core service handles framework generation directly
- **Action**: Remove Generator service dependencies

### 2. API Endpoint Changes
- **OLD**: `POST /generate-enterprise-framework` (Generator)
- **NEW**: `POST /generate-framework` (Core)
- **Action**: Update all API calls

### 3. Request Format Changes
- **OLD**: Complex `project_data` structure
- **NEW**: Simple `parsing_data` and `test_plan` structure
- **Action**: Update request payloads

## Migration Steps

### Step 1: Update API Calls

#### Before (v1.0)
```python
# Generator service call
response = requests.post(
    "http://localhost:8002/generate-enterprise-framework",
    json={
        "project_name": "my_project",
        "framework_type": "enterprise",
        "testing_frameworks": ["selenium"],
        "project_data": complex_data_structure,
        "output_dir": "my_framework"
    }
)
```

#### After (v2.0)
```python
# Core service call
response = requests.post(
    "http://localhost:8000/generate-framework",
    json={
        "parsing_data": parsing_data,
        "test_plan": test_plan,
        "framework_type": "python",
        "output_dir": "my_framework"
    }
)
```

### Step 2: Update Workflow Scripts

#### Before (v1.0)
```python
def test_generator(analysis_data):
    """Test NEO-Generator"""
    generate_data = {
        "project_name": "my_project",
        "framework_type": "enterprise",
        "project_data": analysis_data,
        "output_dir": "white_rabbit"
    }
    
    response = requests.post(
        f"{SERVICES['neo-generator']}/generate-enterprise-framework",
        json=generate_data
    )
```

#### After (v2.0)
```python
def test_framework_generation(analysis_data):
    """Test NEO-Core Framework Generation"""
    parsing_data = analysis_data.get('parsing_data', {})
    test_plan = analysis_data.get('test_plan', {})
    
    framework_data = {
        "parsing_data": parsing_data,
        "test_plan": test_plan,
        "framework_type": "python",
        "output_dir": "white_rabbit"
    }
    
    response = requests.post(
        f"{SERVICES['neo-core']}/generate-framework",
        json=framework_data
    )
```

### Step 3: Update Service Configuration

#### Remove Generator Service
```bash
# Remove from start_services_simple.py
# Remove Generator service startup code
# Update service health checks
```

#### Framework Output Location
- **v1.0**: Generated in `local_services/neo-generator/` subdirectories
- **v2.0**: Generated in `white_rabbit/` (project root)
- **Action**: Update any scripts that expect frameworks in Generator directory

#### Update Service URLs
```python
# Before
SERVICES = {
    "neo-core": "http://localhost:8000",
    "neo-parser": "http://localhost:8001",
    "neo-generator": "http://localhost:8002"  # REMOVE
}

# After
SERVICES = {
    "neo-core": "http://localhost:8000",
    "neo-parser": "http://localhost:8001"
    # Generator removed
}
```

### Step 4: Update Docker Configuration

#### Before (v1.0)
```yaml
# docker-compose.yml
services:
  neo-core:
    # Core service config
  neo-parser:
    # Parser service config
  neo-generator:
    # Generator service config (REMOVE)
```

#### After (v2.0)
```yaml
# docker-compose.yml
services:
  neo-core:
    # Core service config (now includes framework generation)
  neo-parser:
    # Parser service config
  # Generator service removed
```

## Benefits After Migration

### Performance Improvements
- **50% faster** framework generation
- **Reduced memory usage** (one less service)
- **Lower latency** (direct generation)

### Simplified Architecture
- **Fewer moving parts** to maintain
- **Centralized logic** in Core service
- **Easier debugging** and monitoring

### Enhanced Features
- **Universal website support** (any website)
- **Enterprise-grade templates** built-in
- **Real data-driven** test generation

## Rollback Plan

If you need to rollback to v1.0:

1. **Restore Generator service** code
2. **Revert API calls** to use Generator endpoints
3. **Update request formats** back to v1.0 structure
4. **Restart services** with Generator included

## Testing Migration

### 1. Run Migration Test
```bash
python scripts/testing/test_neo_workflow.py
```

Expected output:
```
[SUCCESS] All tests passed!
[OK] NEO Framework is working correctly!
```

### 2. Verify Framework Generation
```bash
# Check generated framework
ls white_rabbit/
ls white_rabbit/src/pages/
ls white_rabbit/src/tests/
```

### 3. Validate Generated Tests
```bash
# Run generated tests
cd white_rabbit/
pytest src/tests/smoke/ -v
```

## Common Issues

### Issue 1: Generator Service Still Referenced
**Error**: `HTTPConnectionPool(host='localhost', port=8002)`
**Solution**: Remove all Generator service references from code

### Issue 2: Request Format Mismatch
**Error**: `400 Bad Request` or missing fields
**Solution**: Update request format to v2.0 structure

### Issue 3: Template Not Found
**Error**: Template files not found
**Solution**: Ensure Core service has templates in `templates/` directory

## Support

### Documentation
- [ARCHITECTURE_V2.md](ARCHITECTURE_V2.md) - Complete v2.0 documentation
- [API_REFERENCE.md](API_REFERENCE.md) - Updated API documentation

### Examples
- See `white_rabbit/` for generated framework example
- Check `scripts/testing/test_neo_workflow.py` for v2.0 usage

---

**Migration Status**: ✅ Complete  
**Version**: 2.0  
**Last Updated**: December 2024
