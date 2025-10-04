# NEO Framework - Technical Documentation

Comprehensive technical documentation for developers and system administrators.

## [INFO] Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Service Architecture](#service-architecture)
3. [Data Flow](#data-flow)
4. [API Specifications](#api-specifications)
5. [Database Schema](#database-schema)
6. [Configuration Management](#configuration-management)
7. [Security Implementation](#security-implementation)
8. [Performance Optimization](#performance-optimization)
9. [Deployment Architecture](#deployment-architecture)
10. [Monitoring and Observability](#monitoring-and-observability)
11. [Development Guidelines](#development-guidelines)
12. [Testing Strategy](#testing-strategy)

## [BUILD] Architecture Overview

### **System Architecture**

```
┌─────────────────────────────────────────────────────────────────┐
│                        NEO Framework                            │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────┐ │
│  │   NEO-Core  │  │ NEO-Parser  │  │NEO-Generator│  │NEO-Runner│ │
│  │   (Port     │  │   (Port     │  │   (Port     │  │  (Port  │ │
│  │    8000)    │  │    8001)    │  │    8002)    │  │  8003)  │ │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────┘ │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────┐ │
│  │   NEO-CI    │  │  Advanced   │  │ Monitoring  │  │Production│ │
│  │   (Port     │  │   Modules   │  │& Observability│ │Deployment│ │
│  │    8004)    │  │             │  │             │  │         │ │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────┘ │
├─────────────────────────────────────────────────────────────────┤
│                    Infrastructure Layer                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────┐ │
│  │   Docker    │  │ Kubernetes  │  │   Database  │  │  Cache  │ │
│  │ Containers  │  │   Cluster   │  │   (SQLite)  │  │ (Redis) │ │
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

### **Technology Stack**

| Component | Technology | Version | Purpose |
|-----------|------------|---------|---------|
| **Backend** | Python | 3.11+ | Core services |
| **Web Framework** | FastAPI | 0.104+ | API services |
| **Database** | SQLite | 3.40+ | Data persistence |
| **Cache** | Redis | 7.0+ | Caching layer |
| **AI/ML** | OpenAI API | 1.6+ | AI analysis |
| **Web Parsing** | Selenium | 4.15+ | Web automation |
| **Web Parsing** | Playwright | 1.40+ | Modern web testing |
| **Test Frameworks** | Pytest, Jest | Latest | Test execution |
| **Containerization** | Docker | 24.0+ | Containerization |
| **Orchestration** | Kubernetes | 1.28+ | Container orchestration |
| **Monitoring** | Custom | - | Observability |

## [BUILD] Service Architecture

### **NEO-Core Service**

**Purpose**: Central orchestration and AI-powered analysis

**Architecture**:
```
┌─────────────────────────────────────────┐
│              NEO-Core                   │
├─────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────────┐  │
│  │   FastAPI   │  │   AI Analyzer   │  │
│  │   Server    │  │   (OpenAI)      │  │
│  └─────────────┘  └─────────────────┘  │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ Orchestrator│  │  Prompt System  │  │
│  │             │  │                 │  │
│  └─────────────┘  └─────────────────┘  │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ Health      │  │   Security      │  │
│  │ Monitor     │  │   Middleware    │  │
│  └─────────────┘  └─────────────────┘  │
└─────────────────────────────────────────┘
```

**Key Components**:
- **FastAPI Server**: REST API endpoints
- **AI Analyzer**: OpenAI integration for analysis
- **Orchestrator**: Service coordination and management
- **Prompt System**: AI prompt management and optimization
- **Health Monitor**: Service health tracking
- **Security Middleware**: Rate limiting and security headers

**Dependencies**:
- OpenAI API for AI analysis
- SQLite for data persistence
- Redis for caching (optional)
- Other NEO services for orchestration

### **NEO-Parser Service**

**Purpose**: Advanced web parsing with stealth capabilities

**Architecture**:
```
┌─────────────────────────────────────────┐
│            NEO-Parser                   │
├─────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────────┐  │
│  │   FastAPI   │  │  Stealth Parser │  │
│  │   Server    │  │   (Selenium)    │  │
│  └─────────────┘  └─────────────────┘  │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ Web Parser  │  │  User-Agent     │  │
│  │ (Base)      │  │  Rotation       │  │
│  └─────────────┘  └─────────────────┘  │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ Element     │  │   Proxy         │  │
│  │ Extractor   │  │   Support       │  │
│  └─────────────┘  └─────────────────┘  │
└─────────────────────────────────────────┘
```

**Key Components**:
- **FastAPI Server**: REST API endpoints
- **Stealth Parser**: Undetected ChromeDriver integration
- **Web Parser Base**: Common parsing functionality
- **User-Agent Rotation**: Anti-detection mechanisms
- **Element Extractor**: DOM element analysis
- **Proxy Support**: IP rotation and anonymity

**Parsing Strategies**:
1. **Selenium Stealth**: Undetected ChromeDriver
2. **Requests-HTML**: Lightweight parsing
3. **CloudScraper**: Cloudflare bypass
4. **Custom Headers**: Advanced request customization

### **NEO-Generator Service**

**Purpose**: Intelligent test generation for multiple frameworks

**Architecture**:
```
┌─────────────────────────────────────────┐
│           NEO-Generator                 │
├─────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────────┐  │
│  │   FastAPI   │  │  Test Generator │  │
│  │   Server    │  │   (Core)        │  │
│  └─────────────┘  └─────────────────┘  │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ Template    │  │  Framework      │  │
│  │ Engine      │  │  Adapters       │  │
│  │ (Jinja2)    │  │                 │  │
│  └─────────────┘  └─────────────────┘  │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ Locator     │  │  Test Data      │  │
│  │ Factory     │  │  Generator      │  │
│  └─────────────┘  └─────────────────┘  │
└─────────────────────────────────────────┘
```

**Key Components**:
- **FastAPI Server**: REST API endpoints
- **Test Generator Core**: Main generation logic
- **Template Engine**: Jinja2-based templating
- **Framework Adapters**: Language/framework specific generators
- **Locator Factory**: Element locator generation
- **Test Data Generator**: Faker-based data generation

**Supported Frameworks**:
- **Python**: Selenium, Pytest, Unittest
- **JavaScript**: Playwright, Jest, Mocha
- **Page Object Model**: POM implementation
- **CI/CD Integration**: GitHub Actions, GitLab CI, Jenkins

### **NEO-Runner Service**

**Purpose**: Advanced test execution and reporting

**Architecture**:
```
┌─────────────────────────────────────────┐
│            NEO-Runner                   │
├─────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────────┐  │
│  │   FastAPI   │  │  Test Executor  │  │
│  │   Server    │  │   (Core)        │  │
│  └─────────────┘  └─────────────────┘  │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ Parallel    │  │  Report         │  │
│  │ Executor    │  │  Generator      │  │
│  └─────────────┘  └─────────────────┘  │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ Browser     │  │  Performance    │  │
│  │ Manager     │  │  Monitor        │  │
│  └─────────────┘  └─────────────────┘  │
└─────────────────────────────────────────┘
```

**Key Components**:
- **FastAPI Server**: REST API endpoints
- **Test Executor Core**: Main execution logic
- **Parallel Executor**: Multi-threaded execution
- **Report Generator**: HTML, JSON, Allure reports
- **Browser Manager**: WebDriver management
- **Performance Monitor**: Execution metrics

**Execution Features**:
- **Parallel Execution**: Multi-threaded test running
- **Multi-Browser Support**: Chrome, Firefox, Safari, Edge
- **Cross-Platform**: Windows, macOS, Linux
- **Docker Integration**: Containerized execution
- **Selenium Grid**: Distributed execution

### **NEO-CI Service**

**Purpose**: CI/CD pipeline integration and management

**Architecture**:
```
┌─────────────────────────────────────────┐
│              NEO-CI                     │
├─────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────────┐  │
│  │   FastAPI   │  │  Pipeline       │  │
│  │   Server    │  │  Manager        │  │
│  └─────────────┘  └─────────────────┘  │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ Platform    │  │  Template       │  │
│  │ Adapters    │  │  Engine         │  │
│  └─────────────┘  └─────────────────┘  │
│  ┌─────────────┐  ┌─────────────────┐  │
│  │ Docker      │  │  Notification   │  │
│  │ Manager     │  │  System         │  │
│  └─────────────┘  └─────────────────┘  │
└─────────────────────────────────────────┘
```

**Key Components**:
- **FastAPI Server**: REST API endpoints
- **Pipeline Manager**: CI/CD pipeline orchestration
- **Platform Adapters**: GitHub Actions, GitLab CI, Jenkins
- **Template Engine**: Pipeline template generation
- **Docker Manager**: Container lifecycle management
- **Notification System**: Build status notifications

**Supported Platforms**:
- **GitHub Actions**: YAML workflow generation
- **GitLab CI**: .gitlab-ci.yml generation
- **Jenkins**: Jenkinsfile generation
- **Azure DevOps**: Azure Pipelines YAML
- **Docker**: Container orchestration

## [UPDATE] Data Flow

### **Complete Test Flow**

```
1. User Request
   ↓
2. NEO-Core (Orchestration)
   ↓
3. NEO-Parser (Web Analysis)
   ↓
4. NEO-Generator (Test Creation)
   ↓
5. NEO-Runner (Test Execution)
   ↓
6. NEO-Core (Result Analysis)
   ↓
7. User Response
```

### **Detailed Data Flow**

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│    User     │───►│  NEO-Core   │───►│ NEO-Parser  │
│  Request    │    │(Orchestrator)│    │(Web Analysis)│
└─────────────┘    └─────────────┘    └─────────────┘
                           │                   │
                           ▼                   ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Results   │◄───│  NEO-Core   │◄───│NEO-Generator│
│  & Reports  │    │(Analysis)   │    │(Test Creation)│
└─────────────┘    └─────────────┘    └─────────────┘
                           ▲
                           │
                   ┌─────────────┐
                   │ NEO-Runner  │
                   │(Execution)  │
                   └─────────────┘
```

### **Data Storage Flow**

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Input     │───►│  Processing │───►│   Storage   │
│   Data      │    │   Layer     │    │   Layer     │
└─────────────┘    └─────────────┘    └─────────────┘
                           │                   │
                           ▼                   ▼
                   ┌─────────────┐    ┌─────────────┐
                   │   Cache     │    │  Database   │
                   │  (Redis)    │    │ (SQLite)    │
                   └─────────────┘    └─────────────┘
```

## 📡 API Specifications

### **REST API Design Principles**

1. **RESTful Design**: Follow REST conventions
2. **JSON Format**: All requests/responses in JSON
3. **HTTP Status Codes**: Proper status code usage
4. **Error Handling**: Consistent error response format
5. **Versioning**: API versioning strategy
6. **Documentation**: OpenAPI/Swagger documentation

### **Common API Patterns**

**Request Format**:
```json
{
  "request_id": "uuid",
  "timestamp": "2024-01-01T00:00:00Z",
  "data": {
    // Request-specific data
  },
  "metadata": {
    "user_id": "user123",
    "session_id": "session456"
  }
}
```

**Response Format**:
```json
{
  "request_id": "uuid",
  "status": "success|error",
  "timestamp": "2024-01-01T00:00:00Z",
  "data": {
    // Response data
  },
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable error message",
    "details": {}
  },
  "metadata": {
    "execution_time": 1.23,
    "version": "1.0.0"
  }
}
```

### **Authentication and Authorization**

**API Key Authentication**:
```http
Authorization: Bearer <api_key>
```

**JWT Token Authentication**:
```http
Authorization: Bearer <jwt_token>
```

**Rate Limiting**:
```http
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1640995200
```

## [DATA] Database Schema

### **Core Tables**

**projects**
```sql
CREATE TABLE projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(50) DEFAULT 'active'
);
```

**analyses**
```sql
CREATE TABLE analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER REFERENCES projects(id),
    analysis_type VARCHAR(100) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    input_data TEXT,
    result_data TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id)
);
```

**test_suites**
```sql
CREATE TABLE test_suites (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER REFERENCES projects(id),
    name VARCHAR(255) NOT NULL,
    framework VARCHAR(100) NOT NULL,
    test_type VARCHAR(100) NOT NULL,
    configuration TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id)
);
```

**test_executions**
```sql
CREATE TABLE test_executions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    test_suite_id INTEGER REFERENCES test_suites(id),
    status VARCHAR(50) NOT NULL,
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    duration REAL,
    results TEXT,
    logs TEXT,
    FOREIGN KEY (test_suite_id) REFERENCES test_suites(id)
);
```

**parsing_results**
```sql
CREATE TABLE parsing_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER REFERENCES projects(id),
    url VARCHAR(500) NOT NULL,
    parse_type VARCHAR(100) NOT NULL,
    elements TEXT,
    metadata TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id)
);
```

### **Advanced Module Tables**

**chaos_experiments**
```sql
CREATE TABLE chaos_experiments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    experiment_type VARCHAR(100) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    configuration TEXT,
    results TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP
);
```

**performance_benchmarks**
```sql
CREATE TABLE performance_benchmarks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(255) NOT NULL,
    benchmark_type VARCHAR(100) NOT NULL,
    metrics TEXT,
    configuration TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**monitoring_metrics**
```sql
CREATE TABLE monitoring_metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    metric_name VARCHAR(255) NOT NULL,
    metric_value REAL NOT NULL,
    metric_type VARCHAR(100) NOT NULL,
    service VARCHAR(100),
    labels TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## [CONFIG] Configuration Management

### **Configuration Hierarchy**

1. **Environment Variables** (Highest Priority)
2. **Configuration Files** (Medium Priority)
3. **Default Values** (Lowest Priority)

### **Configuration Files Structure**

```
config/
├── base.yaml              # Base configuration
├── development.yaml       # Development overrides
├── staging.yaml          # Staging overrides
├── production.yaml       # Production overrides
└── services/
    ├── neo-core.yaml     # NEO-Core specific
    ├── neo-parser.yaml   # NEO-Parser specific
    ├── neo-generator.yaml # NEO-Generator specific
    ├── neo-runner.yaml   # NEO-Runner specific
    └── neo-ci.yaml       # NEO-CI specific
```

### **Configuration Schema**

**Base Configuration**:
```yaml
# config/base.yaml
app:
  name: "NEO Framework"
  version: "1.0.0"
  environment: "development"

database:
  url: "sqlite:///neo_framework.db"
  pool_size: 10
  timeout: 30

cache:
  enabled: true
  url: "redis://localhost:6379"
  ttl: 3600

logging:
  level: "INFO"
  format: "json"
  file: "logs/neo_framework.log"

api:
  host: "0.0.0.0"
  port: 8000
  workers: 1
  timeout: 30

security:
  rate_limit:
    enabled: true
    requests_per_minute: 100
  cors:
    enabled: true
    origins: ["*"]
```

**Service-Specific Configuration**:
```yaml
# config/services/neo-core.yaml
ai:
  provider: "openai"
  model: "gpt-4"
  temperature: 0.7
  max_tokens: 2000
  api_key: "${OPENAI_API_KEY}"

monitoring:
  enabled: true
  interval: 30
  alert_threshold: 80
  webhook_url: "${ALERT_WEBHOOK_URL}"

prompts:
  analysis_prompt: "prompts/analysis.txt"
  strategy_prompt: "prompts/strategy.txt"
  recommendation_prompt: "prompts/recommendation.txt"
```

## 🔒 Security Implementation

### **Security Layers**

1. **Network Security**
   - HTTPS/TLS encryption
   - Firewall configuration
   - VPN access control

2. **Application Security**
   - Input validation and sanitization
   - SQL injection prevention
   - XSS protection
   - CSRF protection

3. **Authentication & Authorization**
   - API key authentication
   - JWT token management
   - Role-based access control (RBAC)
   - Multi-factor authentication (MFA)

4. **Data Security**
   - Encryption at rest
   - Encryption in transit
   - Secure key management
   - Data anonymization

### **Security Middleware**

```python
# Security middleware implementation
class SecurityMiddleware:
    def __init__(self):
        self.rate_limiter = RateLimiter()
        self.xss_protector = XSSProtector()
        self.sql_injection_detector = SQLInjectionDetector()
    
    async def __call__(self, request, call_next):
        # Rate limiting
        if not self.rate_limiter.is_allowed(request):
            return JSONResponse(
                status_code=429,
                content={"error": "Rate limit exceeded"}
            )
        
        # XSS protection
        request = self.xss_protector.sanitize(request)
        
        # SQL injection detection
        if self.sql_injection_detector.detect(request):
            return JSONResponse(
                status_code=400,
                content={"error": "Potential SQL injection detected"}
            )
        
        response = await call_next(request)
        
        # Security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        
        return response
```

### **API Security**

**Rate Limiting**:
```python
# Rate limiting configuration
RATE_LIMITS = {
    "default": "100/minute",
    "analysis": "10/minute",
    "generation": "5/minute",
    "execution": "2/minute"
}
```

**Input Validation**:
```python
# Pydantic models for input validation
class AnalysisRequest(BaseModel):
    url: HttpUrl
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    
    @validator('url')
    def validate_url(cls, v):
        if not v.scheme in ['http', 'https']:
            raise ValueError('URL must use HTTP or HTTPS')
        return v
```

## ⚡ Performance Optimization

### **Performance Strategies**

1. **Caching**
   - Redis for session caching
   - In-memory caching for frequent data
   - CDN for static assets

2. **Database Optimization**
   - Connection pooling
   - Query optimization
   - Indexing strategy
   - Read replicas

3. **Async Processing**
   - Asynchronous I/O operations
   - Background task processing
   - Non-blocking operations

4. **Resource Management**
   - Memory optimization
   - CPU usage monitoring
   - Garbage collection tuning

### **Caching Strategy**

```python
# Multi-level caching implementation
class CacheManager:
    def __init__(self):
        self.l1_cache = {}  # In-memory cache
        self.l2_cache = redis.Redis()  # Redis cache
        self.ttl = {
            'short': 300,    # 5 minutes
            'medium': 3600,  # 1 hour
            'long': 86400    # 24 hours
        }
    
    async def get(self, key: str, cache_level: str = 'medium'):
        # L1 cache check
        if key in self.l1_cache:
            return self.l1_cache[key]
        
        # L2 cache check
        value = self.l2_cache.get(key)
        if value:
            self.l1_cache[key] = value
            return value
        
        return None
    
    async def set(self, key: str, value: any, cache_level: str = 'medium'):
        ttl = self.ttl.get(cache_level, 3600)
        
        # Set in both caches
        self.l1_cache[key] = value
        self.l2_cache.setex(key, ttl, value)
```

### **Database Optimization**

```python
# Database connection pooling
class DatabaseManager:
    def __init__(self):
        self.pool = create_async_pool(
            database_url=settings.DATABASE_URL,
            min_size=5,
            max_size=20,
            max_queries=50000,
            max_inactive_connection_lifetime=300
        )
    
    async def execute_query(self, query: str, params: dict = None):
        async with self.pool.acquire() as connection:
            result = await connection.fetch(query, params)
            return result
```

## [START] Deployment Architecture

### **Container Architecture**

```yaml
# docker-compose.yml
version: '3.8'
services:
  neo-core:
    build: ./neo-core
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/neo
      - REDIS_URL=redis://redis:6379
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    depends_on:
      - db
      - redis
    volumes:
      - ./data:/app/data
      - ./logs:/app/logs

  neo-parser:
    build: ./neo-parser
    ports:
      - "8001:8001"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/neo
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - ./data:/app/data

  # ... other services

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=neo
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data

volumes:
  postgres_data:
  redis_data:
```

### **Kubernetes Deployment**

```yaml
# k8s/neo-core-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: neo-core
  labels:
    app: neo-core
spec:
  replicas: 3
  selector:
    matchLabels:
      app: neo-core
  template:
    metadata:
      labels:
        app: neo-core
    spec:
      containers:
      - name: neo-core
        image: neo-framework/core:latest
        ports:
        - containerPort: 8000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: neo-secrets
              key: database-url
        - name: OPENAI_API_KEY
          valueFrom:
            secretKeyRef:
              name: neo-secrets
              key: openai-api-key
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
```

### **Scaling Strategy**

**Horizontal Scaling**:
- Multiple service instances
- Load balancer distribution
- Auto-scaling based on metrics

**Vertical Scaling**:
- Resource limit increases
- CPU and memory optimization
- Performance tuning

**Database Scaling**:
- Read replicas for read operations
- Connection pooling
- Query optimization

## [STATS] Monitoring and Observability

### **Monitoring Stack**

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Application   │    │   Infrastructure│    │     Business    │
│    Metrics      │    │     Metrics     │    │     Metrics     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Prometheus    │    │     Grafana     │    │    Alerting     │
│   (Metrics)     │    │  (Dashboards)   │    │   (Alerts)      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 ▼
                    ┌─────────────────┐
                    │      ELK        │
                    │   (Logging)     │
                    └─────────────────┘
```

### **Metrics Collection**

**Application Metrics**:
- Request rate and latency
- Error rates and types
- Business logic metrics
- Custom application metrics

**Infrastructure Metrics**:
- CPU, memory, disk usage
- Network I/O and latency
- Database performance
- Container metrics

**Business Metrics**:
- Test execution success rates
- Analysis completion times
- User engagement metrics
- Cost and resource utilization

### **Logging Strategy**

**Log Levels**:
- **DEBUG**: Detailed information for debugging
- **INFO**: General information about operations
- **WARNING**: Warning messages for potential issues
- **ERROR**: Error messages for failed operations
- **CRITICAL**: Critical errors requiring immediate attention

**Log Format**:
```json
{
  "timestamp": "2024-01-01T00:00:00Z",
  "level": "INFO",
  "service": "neo-core",
  "message": "Analysis completed successfully",
  "request_id": "uuid",
  "user_id": "user123",
  "duration": 1.23,
  "metadata": {
    "analysis_type": "web_app",
    "project_id": "proj456"
  }
}
```

### **Alerting Rules**

**Critical Alerts**:
- Service down
- High error rate (>5%)
- Database connection failure
- Memory usage >90%

**Warning Alerts**:
- High response time (>5s)
- CPU usage >80%
- Disk usage >85%
- Test failure rate >10%

**Info Alerts**:
- Deployment completed
- New user registration
- Scheduled maintenance

## 👨‍💻 Development Guidelines

### **Code Standards**

**Python Code Style**:
- Follow PEP 8 guidelines
- Use type hints
- Write docstrings for all functions
- Use meaningful variable names
- Keep functions small and focused

**JavaScript Code Style**:
- Follow ESLint configuration
- Use modern ES6+ features
- Write JSDoc comments
- Use consistent indentation
- Avoid global variables

### **Git Workflow**

**Branch Strategy**:
- `main`: Production-ready code
- `develop`: Integration branch
- `feature/*`: Feature development
- `hotfix/*`: Critical bug fixes
- `release/*`: Release preparation

**Commit Messages**:
```
type(scope): description

feat(parser): add stealth mode support
fix(core): resolve memory leak in AI analyzer
docs(api): update endpoint documentation
test(runner): add performance benchmarks
```

### **Testing Requirements**

**Unit Tests**:
- Minimum 80% code coverage
- Test all public methods
- Mock external dependencies
- Use descriptive test names

**Integration Tests**:
- Test service interactions
- Use test databases
- Test API endpoints
- Verify data flow

**End-to-End Tests**:
- Test complete user workflows
- Use real browsers
- Test error scenarios
- Verify business logic

### **Code Review Process**

1. **Create Pull Request**
   - Clear description
   - Link to issues
   - Add reviewers

2. **Review Checklist**
   - Code quality
   - Test coverage
   - Documentation
   - Security considerations

3. **Approval Process**
   - At least 2 approvals
   - All checks passing
   - No conflicts

4. **Merge Strategy**
   - Squash and merge
   - Delete feature branch
   - Update documentation

## 🧪 Testing Strategy

### **Testing Pyramid**

```
        ┌─────────────┐
        │   E2E Tests │  ← Few, High-level
        │   (10%)     │
        └─────────────┘
       ┌─────────────────┐
       │ Integration     │  ← Some, Medium-level
       │ Tests (20%)     │
       └─────────────────┘
      ┌─────────────────────┐
      │   Unit Tests        │  ← Many, Low-level
      │   (70%)             │
      └─────────────────────┘
```

### **Test Types**

**Unit Tests**:
- Test individual functions
- Mock external dependencies
- Fast execution
- High coverage

**Integration Tests**:
- Test service interactions
- Use test databases
- Medium execution time
- Focus on data flow

**End-to-End Tests**:
- Test complete workflows
- Use real browsers
- Slow execution
- High confidence

**Performance Tests**:
- Load testing
- Stress testing
- Memory profiling
- Response time analysis

### **Test Data Management**

**Test Data Strategy**:
- Use factories for test data
- Isolate test data
- Clean up after tests
- Use realistic data

**Test Database**:
- Separate test database
- Reset between tests
- Use transactions
- Mock external services

### **Continuous Testing**

**Pre-commit Hooks**:
- Lint code
- Run unit tests
- Check formatting
- Validate configuration

**CI/CD Pipeline**:
- Run all tests
- Generate reports
- Deploy to staging
- Notify on failures

---

**NEO Framework - Technical Documentation**  
*Comprehensive technical guide for developers and system administrators*
