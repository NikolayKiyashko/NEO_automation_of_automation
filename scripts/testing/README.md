# Testing Scripts

Scripts for testing and validation of the NEO Framework.

## 📋 Available Scripts

### `test_neo_system.py`
**Purpose**: Comprehensive testing of all NEO Framework components

**Usage**:
```bash
python scripts/testing/test_neo_system.py
```

**Features**:
- Tests all NEO services
- Validates API endpoints
- Checks service integration
- Performs end-to-end testing

### `test_neo_workflow.py`
**Purpose**: Test the complete NEO Framework workflow

**Usage**:
```bash
python scripts/testing/test_neo_workflow.py
```

**Features**:
- Tests workflow execution
- Validates data flow
- Checks service communication
- Verifies result generation

### `test_simple.py`
**Purpose**: Simple validation tests

**Usage**:
```bash
python scripts/testing/test_simple.py
```

**Features**:
- Basic functionality tests
- Quick validation
- Minimal dependencies

### `test_workflow_debug.py`
**Purpose**: Debug workflow execution

**Usage**:
```bash
python scripts/testing/test_workflow_debug.py
```

**Features**:
- Detailed debugging information
- Step-by-step execution tracking
- Error analysis
- Performance monitoring

### `test_runner_debug.py`
**Purpose**: Debug test runner functionality

**Usage**:
```bash
python scripts/testing/test_runner_debug.py
```

**Features**:
- Test execution debugging
- Selenium Hub integration testing
- Result collection validation

### `test_path_debug.py`
**Purpose**: Debug path resolution issues

**Usage**:
```bash
python scripts/testing/test_path_debug.py
```

**Features**:
- Path resolution testing
- File system validation
- Import path debugging

## 🧪 Test Categories

### **Integration Tests**
- Service communication
- API endpoint validation
- Data flow verification

### **Unit Tests**
- Individual component testing
- Function validation
- Error handling

### **End-to-End Tests**
- Complete workflow testing
- User journey validation
- Result verification

### **Debug Tests**
- Troubleshooting utilities
- Performance analysis
- Error investigation

## 🚀 Running Tests

### Run all tests:
```bash
python scripts/testing/test_neo_system.py
```

### Run workflow tests:
```bash
python scripts/testing/test_neo_workflow.py
```

### Run simple validation:
```bash
python scripts/testing/test_simple.py
```

### Debug workflow:
```bash
python scripts/testing/test_workflow_debug.py
```

## 📊 Test Results

Test results are typically saved to:
- `test_results/` directory
- Console output for immediate feedback
- Log files for detailed analysis

## 🔧 Configuration

Tests use the same configuration as the main NEO Framework:
- Service URLs and ports
- Docker container settings
- Database connections
- Environment variables
