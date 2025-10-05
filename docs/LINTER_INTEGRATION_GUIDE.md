---
version: "1.0.0"
last_updated: "2024-01-15"
commit_hash: "8b7667c"
last_reviewed: "2024-01-15"
reviewer: "developer"
status: "current"
changelog:
  - version: "1.0.0"
    date: "2024-01-15"
    commit: "8b7667c"
    changes: ["Initial linter integration documentation"]
---

# Linter Integration Guide

## Overview

The NEO project includes a comprehensive code quality and security linting system that ensures high code standards and identifies potential security vulnerabilities.

## Linter Components

### 1. Bandit (Python Security)
- **Purpose**: Python security vulnerability scanner
- **Configuration**: `.bandit`
- **Scope**: All Python files
- **Focus**: Security issues, hardcoded passwords, insecure functions

### 2. Pylint (Python Code Analysis)
- **Purpose**: Python code quality and style analysis
- **Configuration**: `.pylintrc`
- **Scope**: Python source files
- **Focus**: Code quality, style consistency, complexity analysis

### 3. yamllint (YAML Validation)
- **Purpose**: YAML file validation and style checking
- **Configuration**: `.yamllint`
- **Scope**: All YAML files
- **Focus**: Syntax validation, indentation, line length

### 4. ESLint (JavaScript/TypeScript)
- **Purpose**: JavaScript/TypeScript code analysis
- **Configuration**: `.eslintrc.json`
- **Scope**: JS/TS files
- **Focus**: Code quality, style consistency, potential bugs

### 5. Hadolint (Dockerfile Analysis)
- **Purpose**: Dockerfile security and best practices
- **Configuration**: `.hadolint.yaml`
- **Scope**: Dockerfile files
- **Focus**: Security vulnerabilities, best practices

### 6. Semgrep (Multi-language Security)
- **Purpose**: Multi-language security scanning
- **Configuration**: `.semgrep.yml`
- **Scope**: Multiple languages
- **Focus**: Security vulnerabilities, code patterns

## Integration Points

### Pre-commit Hooks
- **File**: `.pre-commit-config.yaml`
- **Purpose**: Automatic linting before commits
- **Benefits**: Prevents bad code from entering repository

### IDE Integration
- **VSCode Configuration**: `.vscode/settings.json`
- **Extensions**: `.vscode/extensions.json`
- **Purpose**: Real-time feedback during development
- **Benefits**: Immediate issue identification

### CI/CD Pipeline
- **Integration**: GitHub Actions
- **Purpose**: Automated quality checks
- **Benefits**: Consistent quality across all environments

## Usage

### Manual Linting
```bash
# Run all linters
pre-commit run --all-files

# Run specific linter
bandit -r . -f json -o bandit-report.json
pylint --rcfile=.pylintrc local_services/
yamllint -d relaxed .
semgrep --config=auto --json --output=semgrep-report.json
```

### IDE Integration
1. Install recommended VSCode extensions
2. Configure workspace settings
3. Enable real-time linting
4. Use integrated problem matcher

### Pre-commit Setup
```bash
# Install pre-commit
pip install pre-commit

# Install hooks
pre-commit install

# Test hooks
pre-commit run --all-files
```

## Configuration

### Security Focus
- **Bandit**: High severity and confidence levels
- **Semgrep**: Security-focused rules
- **Hadolint**: Docker security best practices

### Quality Standards
- **Pylint**: Comprehensive code analysis
- **ESLint**: Modern JavaScript standards
- **yamllint**: YAML best practices

### Performance
- **Parallel execution** where possible
- **Caching** for repeated scans
- **Selective scanning** based on file changes

## Feature Flags

### Development Environment
- All linters enabled
- IDE integration active
- Real-time feedback

### Production Environment
- Security-focused linters only
- IDE integration disabled
- Automated scanning only

## Benefits

### Security
- **Vulnerability Detection**: Early identification of security issues
- **Best Practices**: Enforcement of security guidelines
- **Compliance**: Meeting security standards

### Quality
- **Code Consistency**: Uniform coding standards
- **Bug Prevention**: Early detection of potential issues
- **Maintainability**: Cleaner, more maintainable code

### Developer Experience
- **Real-time Feedback**: Immediate issue identification
- **Automated Workflow**: Seamless integration with development process
- **Learning Tool**: Educational feedback for developers

## Troubleshooting

### Common Issues
1. **False Positives**: Adjust configuration rules
2. **Performance**: Optimize scanning scope
3. **Integration**: Check IDE and tool versions

### Configuration Updates
- Modify respective configuration files
- Test changes with sample code
- Update documentation

## Metrics

### Quality Metrics
- **Test Coverage**: 100%
- **Performance Impact**: Low
- **Security Impact**: Critical

### Adoption
- **Developer Usage**: Real-time IDE integration
- **CI/CD Integration**: Automated pipeline checks
- **Compliance**: Security and quality standards

## Future Enhancements

### Planned Features
- **Custom Rules**: Project-specific linting rules
- **Integration**: Additional IDE support
- **Metrics**: Detailed quality reporting
- **Automation**: Enhanced CI/CD integration

### Roadmap
- **Q1 2024**: Enhanced security rules
- **Q2 2024**: Performance optimization
- **Q3 2024**: Advanced reporting
- **Q4 2024**: AI-powered suggestions
