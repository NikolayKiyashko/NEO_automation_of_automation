# Utility Scripts

General utility scripts for NEO Framework maintenance and configuration.

## 📋 Available Scripts

### `add_security_middleware.py`
**Purpose**: Add security middleware to NEO Framework services

**Usage**:
```bash
python scripts/utilities/add_security_middleware.py
```

**Features**:
- Adds security headers
- Implements rate limiting
- Configures CORS settings
- Sets up authentication middleware

### `disable_security_middleware.py`
**Purpose**: Disable security middleware for development

**Usage**:
```bash
python scripts/utilities/disable_security_middleware.py
```

**Features**:
- Removes security restrictions
- Disables rate limiting
- Opens CORS for development
- Removes authentication requirements

### `documentation_integration_system.py`
**Purpose**: Documentation management and integration utilities

**Usage**:
```bash
python scripts/utilities/documentation_integration_system.py
```

**Features**:
- Generates API documentation
- Updates README files
- Manages documentation structure
- Integrates with external docs

### `prompt_integration_system.py`
**Purpose**: AI prompt management and integration

**Usage**:
```bash
python scripts/utilities/prompt_integration_system.py
```

**Features**:
- Manages AI prompts
- Updates prompt templates
- Integrates with NEO-Core
- Optimizes prompt performance

## 🔧 Configuration Scripts

### Security Configuration
- **Enable Security**: Use `add_security_middleware.py` for production
- **Disable Security**: Use `disable_security_middleware.py` for development
- **Custom Settings**: Modify scripts for specific requirements

### Documentation Management
- **Auto-generation**: Updates documentation automatically
- **Structure Management**: Maintains consistent documentation structure
- **Integration**: Connects with external documentation systems

### Prompt Management
- **Template Updates**: Manages AI prompt templates
- **Optimization**: Improves prompt effectiveness
- **Integration**: Connects with NEO-Core AI system

## 🚀 Usage Examples

### Enable security for production:
```bash
python scripts/utilities/add_security_middleware.py
```

### Disable security for development:
```bash
python scripts/utilities/disable_security_middleware.py
```

### Update documentation:
```bash
python scripts/utilities/documentation_integration_system.py
```

### Manage AI prompts:
```bash
python scripts/utilities/prompt_integration_system.py
```

## ⚠️ Important Notes

### Security Scripts
- **Production**: Always use security middleware in production
- **Development**: Can disable for easier development
- **Testing**: Ensure security is enabled for security tests

### Documentation Scripts
- **Backup**: Always backup documentation before updates
- **Validation**: Verify generated documentation
- **Integration**: Test with external systems

### Prompt Scripts
- **Testing**: Test prompts thoroughly before deployment
- **Backup**: Keep backup copies of working prompts
- **Monitoring**: Monitor prompt performance after changes

## 🔍 Troubleshooting

### Security Issues
- Check middleware configuration
- Verify service restart after changes
- Review security logs

### Documentation Issues
- Check file permissions
- Verify template syntax
- Review generation logs

### Prompt Issues
- Validate prompt syntax
- Test with sample data
- Check NEO-Core integration
