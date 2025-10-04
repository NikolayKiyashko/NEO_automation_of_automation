# NEO Framework - Deployment Guide

Comprehensive deployment guide for different environments and scenarios.

## [INFO] Table of Contents

1. [Prerequisites](#prerequisites)
2. [Local Development](#local-development)
3. [Docker Deployment](#docker-deployment)
4. [Kubernetes Deployment](#kubernetes-deployment)
5. [Cloud Deployment](#cloud-deployment)
6. [Production Deployment](#production-deployment)
7. [Scaling and High Availability](#scaling-and-high-availability)
8. [Monitoring and Maintenance](#monitoring-and-maintenance)
9. [Troubleshooting](#troubleshooting)
10. [Security Considerations](#security-considerations)

## [FIX] Prerequisites

### **System Requirements**

**Minimum Requirements**:
- CPU: 2 cores
- RAM: 4GB
- Storage: 20GB SSD
- OS: Linux (Ubuntu 20.04+), macOS (10.15+), Windows 10+

**Recommended Requirements**:
- CPU: 4+ cores
- RAM: 8GB+
- Storage: 50GB+ SSD
- OS: Linux (Ubuntu 22.04+), macOS (12+), Windows 11+

### **Software Dependencies**

**Required Software**:
- Python 3.11+
- Node.js 16+ (for JavaScript testing)
- Git
- Docker (for containerized deployment)
- Kubernetes (for orchestrated deployment)

**Optional Software**:
- Redis (for caching)
- PostgreSQL (for production database)
- Nginx (for load balancing)
- Prometheus (for monitoring)
- Grafana (for dashboards)

### **Environment Variables**

**Required Variables**:
```bash
# OpenAI API Key (required for AI analysis)
export OPENAI_API_KEY="your_openai_api_key_here"

# Database Configuration
export DATABASE_URL="sqlite:///neo_framework.db"  # or PostgreSQL URL

# Service Ports
export NEO_CORE_PORT=8000
export NEO_PARSER_PORT=8001
export NEO_GENERATOR_PORT=8002
export NEO_RUNNER_PORT=8003
export NEO_CI_PORT=8004
```

**Optional Variables**:
```bash
# Redis Configuration
export REDIS_URL="redis://localhost:6379"

# Monitoring Configuration
export MONITORING_ENABLED=true
export ALERT_WEBHOOK_URL="https://hooks.slack.com/your-webhook"

# Security Configuration
export SECRET_KEY="your_secret_key_here"
export JWT_SECRET="your_jwt_secret_here"

# Logging Configuration
export LOG_LEVEL="INFO"
export LOG_FORMAT="json"
```

## 🏠 Local Development

### **Quick Start**

1. **Clone Repository**
```bash
git clone https://github.com/your-org/neo-framework.git
cd neo-framework
```

2. **Create Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Set Environment Variables**
```bash
export OPENAI_API_KEY="your_api_key_here"
```

5. **Start Services**
```bash
python start_services.py
```

6. **Verify Installation**
```bash
python quick_health_check.py
```

### **Development Setup**

**Directory Structure**:
```
neo-framework/
├── neo-core/              # Core service
├── neo-parser/            # Parser service
├── neo-generator/         # Generator service
├── neo-runner/            # Runner service
├── neo-ci/                # CI service
├── chaos_engineering/     # Chaos engineering module
├── performance_optimization/ # Performance module
├── e2e_scenarios/         # E2E scenarios module
├── monitoring_observability/ # Monitoring module
├── production_deployment/ # Deployment module
├── docs/                  # Documentation
├── tests/                 # Test files
├── data/                  # Data directory
├── logs/                  # Log files
├── requirements.txt       # Python dependencies
├── docker-compose.yml     # Docker configuration
└── start_services.py      # Service starter script
```

**Configuration Files**:
```bash
# Create configuration directory
mkdir -p config/services

# Copy example configurations
cp config/examples/*.yaml config/
cp config/examples/services/*.yaml config/services/
```

**Database Setup**:
```bash
# Initialize SQLite database
python -c "from neo_core.database import init_db; init_db()"

# Or setup PostgreSQL
createdb neo_framework
python -c "from neo_core.database import init_db; init_db()"
```

### **Development Workflow**

1. **Start Development Environment**
```bash
# Start all services in development mode
python start_services.py --dev

# Or start individual services
python neo-core/main.py --dev
python neo-parser/main.py --dev
python neo-generator/main.py --dev
python neo-runner/main.py --dev
python neo-ci/main.py --dev
```

2. **Run Tests**
```bash
# Run all tests
pytest tests/

# Run specific test suite
pytest tests/test_core.py

# Run with coverage
pytest --cov=neo_core tests/
```

3. **Code Quality Checks**
```bash
# Lint code
flake8 neo-core/
black neo-core/
isort neo-core/

# Type checking
mypy neo-core/
```

4. **Generate Documentation**
```bash
# Generate API documentation
python -m sphinx docs/ docs/_build/

# Generate code documentation
pydoc -w neo_core/
```

## [DOCKER] Docker Deployment

### **Single Container Deployment**

**Dockerfile**:
```dockerfile
# neo-framework/Dockerfile
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    wget \
    gnupg \
    unzip \
    chromium \
    chromium-driver \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create data directory
RUN mkdir -p data logs

# Set environment variables
ENV PYTHONPATH=/app
ENV CHROME_BIN=/usr/bin/chromium
ENV CHROMEDRIVER_PATH=/usr/bin/chromedriver

# Expose ports
EXPOSE 8000 8001 8002 8003 8004

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Start all services
CMD ["python", "start_services.py"]
```

**Build and Run**:
```bash
# Build image
docker build -t neo-framework:latest .

# Run container
docker run -d \
  --name neo-framework \
  -p 8000:8000 \
  -p 8001:8001 \
  -p 8002:8002 \
  -p 8003:8003 \
  -p 8004:8004 \
  -e OPENAI_API_KEY="your_api_key_here" \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/logs:/app/logs \
  neo-framework:latest
```

### **Multi-Container Deployment**

**docker-compose.yml**:
```yaml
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
    restart: unless-stopped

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
    restart: unless-stopped

  neo-generator:
    build: ./neo-generator
    ports:
      - "8002:8002"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/neo
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - ./data:/app/data
    restart: unless-stopped

  neo-runner:
    build: ./neo-runner
    ports:
      - "8003:8003"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/neo
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - ./data:/app/data
    restart: unless-stopped

  neo-ci:
    build: ./neo-ci
    ports:
      - "8004:8004"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/neo
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - ./data:/app/data
    restart: unless-stopped

  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=neo
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - neo-core
      - neo-parser
      - neo-generator
      - neo-runner
      - neo-ci
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
```

**Deploy with Docker Compose**:
```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Scale services
docker-compose up -d --scale neo-core=3

# Stop services
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

### **Production Docker Configuration**

**Production docker-compose.yml**:
```yaml
version: '3.8'

services:
  neo-core:
    image: neo-framework/core:latest
    deploy:
      replicas: 3
      resources:
        limits:
          cpus: '1.0'
          memory: 1G
        reservations:
          cpus: '0.5'
          memory: 512M
      restart_policy:
        condition: on-failure
        delay: 5s
        max_attempts: 3
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - REDIS_URL=${REDIS_URL}
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - LOG_LEVEL=WARNING
    volumes:
      - neo_data:/app/data
    networks:
      - neo_network

  # ... other services

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - neo-core
    networks:
      - neo_network

networks:
  neo_network:
    driver: overlay

volumes:
  neo_data:
    driver: local
```

## ☸️ Kubernetes Deployment

### **Namespace and RBAC**

**namespace.yaml**:
```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: neo-framework
  labels:
    name: neo-framework
```

**rbac.yaml**:
```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: neo-framework
  namespace: neo-framework
---
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: neo-framework
  namespace: neo-framework
rules:
- apiGroups: [""]
  resources: ["pods", "services", "configmaps", "secrets"]
  verbs: ["get", "list", "watch", "create", "update", "patch", "delete"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: neo-framework
  namespace: neo-framework
subjects:
- kind: ServiceAccount
  name: neo-framework
  namespace: neo-framework
roleRef:
  kind: Role
  name: neo-framework
  apiGroup: rbac.authorization.k8s.io
```

### **ConfigMaps and Secrets**

**configmap.yaml**:
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: neo-config
  namespace: neo-framework
data:
  database_url: "postgresql://user:pass@postgres:5432/neo"
  redis_url: "redis://redis:6379"
  log_level: "INFO"
  log_format: "json"
```

**secrets.yaml**:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: neo-secrets
  namespace: neo-framework
type: Opaque
data:
  openai-api-key: <base64-encoded-api-key>
  database-password: <base64-encoded-password>
  jwt-secret: <base64-encoded-jwt-secret>
```

### **Deployments**

**neo-core-deployment.yaml**:
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: neo-core
  namespace: neo-framework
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
      serviceAccountName: neo-framework
      containers:
      - name: neo-core
        image: neo-framework/core:latest
        ports:
        - containerPort: 8000
        env:
        - name: DATABASE_URL
          valueFrom:
            configMapKeyRef:
              name: neo-config
              key: database_url
        - name: REDIS_URL
          valueFrom:
            configMapKeyRef:
              name: neo-config
              key: redis_url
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
        volumeMounts:
        - name: neo-data
          mountPath: /app/data
      volumes:
      - name: neo-data
        persistentVolumeClaim:
          claimName: neo-data-pvc
```

### **Services**

**neo-core-service.yaml**:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: neo-core-service
  namespace: neo-framework
  labels:
    app: neo-core
spec:
  selector:
    app: neo-core
  ports:
  - port: 8000
    targetPort: 8000
    protocol: TCP
  type: ClusterIP
```

### **Ingress**

**ingress.yaml**:
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: neo-ingress
  namespace: neo-framework
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
    cert-manager.io/cluster-issuer: "letsencrypt-prod"
spec:
  tls:
  - hosts:
    - neo.example.com
    secretName: neo-tls
  rules:
  - host: neo.example.com
    http:
      paths:
      - path: /core
        pathType: Prefix
        backend:
          service:
            name: neo-core-service
            port:
              number: 8000
      - path: /parser
        pathType: Prefix
        backend:
          service:
            name: neo-parser-service
            port:
              number: 8001
      - path: /generator
        pathType: Prefix
        backend:
          service:
            name: neo-generator-service
            port:
              number: 8002
      - path: /runner
        pathType: Prefix
        backend:
          service:
            name: neo-runner-service
            port:
              number: 8003
      - path: /ci
        pathType: Prefix
        backend:
          service:
            name: neo-ci-service
            port:
              number: 8004
```

### **Deploy to Kubernetes**

```bash
# Create namespace and RBAC
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/rbac.yaml

# Create secrets and configmaps
kubectl apply -f k8s/secrets.yaml
kubectl apply -f k8s/configmap.yaml

# Deploy services
kubectl apply -f k8s/neo-core-deployment.yaml
kubectl apply -f k8s/neo-parser-deployment.yaml
kubectl apply -f k8s/neo-generator-deployment.yaml
kubectl apply -f k8s/neo-runner-deployment.yaml
kubectl apply -f k8s/neo-ci-deployment.yaml

# Create services
kubectl apply -f k8s/neo-core-service.yaml
kubectl apply -f k8s/neo-parser-service.yaml
kubectl apply -f k8s/neo-generator-service.yaml
kubectl apply -f k8s/neo-runner-service.yaml
kubectl apply -f k8s/neo-ci-service.yaml

# Create ingress
kubectl apply -f k8s/ingress.yaml

# Check deployment status
kubectl get pods -n neo-framework
kubectl get services -n neo-framework
kubectl get ingress -n neo-framework
```

## ☁️ Cloud Deployment

### **AWS Deployment**

**EKS Cluster Setup**:
```bash
# Create EKS cluster
eksctl create cluster \
  --name neo-framework \
  --region us-west-2 \
  --nodegroup-name workers \
  --node-type t3.medium \
  --nodes 3 \
  --nodes-min 1 \
  --nodes-max 5 \
  --managed

# Update kubeconfig
aws eks update-kubeconfig --region us-west-2 --name neo-framework
```

**RDS Database**:
```bash
# Create RDS PostgreSQL instance
aws rds create-db-instance \
  --db-instance-identifier neo-framework-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --master-username admin \
  --master-user-password your-password \
  --allocated-storage 20 \
  --vpc-security-group-ids sg-12345678
```

**ElastiCache Redis**:
```bash
# Create ElastiCache Redis cluster
aws elasticache create-cache-cluster \
  --cache-cluster-id neo-framework-redis \
  --cache-node-type cache.t3.micro \
  --engine redis \
  --num-cache-nodes 1
```

### **Google Cloud Deployment**

**GKE Cluster Setup**:
```bash
# Create GKE cluster
gcloud container clusters create neo-framework \
  --zone us-central1-a \
  --num-nodes 3 \
  --machine-type e2-medium \
  --enable-autoscaling \
  --min-nodes 1 \
  --max-nodes 5

# Get cluster credentials
gcloud container clusters get-credentials neo-framework --zone us-central1-a
```

**Cloud SQL Database**:
```bash
# Create Cloud SQL PostgreSQL instance
gcloud sql instances create neo-framework-db \
  --database-version POSTGRES_13 \
  --tier db-f1-micro \
  --region us-central1
```

### **Azure Deployment**

**AKS Cluster Setup**:
```bash
# Create resource group
az group create --name neo-framework-rg --location eastus

# Create AKS cluster
az aks create \
  --resource-group neo-framework-rg \
  --name neo-framework \
  --node-count 3 \
  --node-vm-size Standard_B2s \
  --enable-addons monitoring \
  --generate-ssh-keys

# Get cluster credentials
az aks get-credentials --resource-group neo-framework-rg --name neo-framework
```

## [START] Production Deployment

### **Production Checklist**

**Pre-deployment**:
- [ ] All tests passing
- [ ] Security scan completed
- [ ] Performance testing done
- [ ] Backup strategy in place
- [ ] Monitoring configured
- [ ] Alerting set up
- [ ] Documentation updated
- [ ] Rollback plan ready

**Deployment**:
- [ ] Blue-green deployment
- [ ] Database migrations
- [ ] Configuration updates
- [ ] Service health checks
- [ ] Load balancer configuration
- [ ] SSL certificates
- [ ] DNS updates

**Post-deployment**:
- [ ] Smoke tests
- [ ] Performance monitoring
- [ ] Error rate monitoring
- [ ] User acceptance testing
- [ ] Documentation updates

### **Production Configuration**

**Environment Variables**:
```bash
# Production environment variables
export ENVIRONMENT=production
export LOG_LEVEL=WARNING
export DEBUG=false
export DATABASE_URL=postgresql://user:pass@prod-db:5432/neo
export REDIS_URL=redis://prod-redis:6379
export OPENAI_API_KEY=your_production_api_key
export SECRET_KEY=your_production_secret_key
export JWT_SECRET=your_production_jwt_secret
export MONITORING_ENABLED=true
export ALERT_WEBHOOK_URL=https://hooks.slack.com/prod-webhook
```

**Resource Limits**:
```yaml
# Production resource limits
resources:
  requests:
    memory: "1Gi"
    cpu: "500m"
  limits:
    memory: "2Gi"
    cpu: "1000m"
```

**Security Configuration**:
```yaml
# Production security settings
security:
  rate_limit:
    enabled: true
    requests_per_minute: 1000
  cors:
    enabled: true
    origins: ["https://yourdomain.com"]
  ssl:
    enabled: true
    redirect_http: true
```

## 📈 Scaling and High Availability

### **Horizontal Scaling**

**Auto-scaling Configuration**:
```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: neo-core-hpa
  namespace: neo-framework
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: neo-core
  minReplicas: 3
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
```

**Load Balancer Configuration**:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: neo-load-balancer
  namespace: neo-framework
  annotations:
    service.beta.kubernetes.io/aws-load-balancer-type: nlb
spec:
  type: LoadBalancer
  selector:
    app: neo-framework
  ports:
  - port: 80
    targetPort: 8000
    protocol: TCP
```

### **Database Scaling**

**Read Replicas**:
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: neo-db-config
  namespace: neo-framework
data:
  master_url: "postgresql://user:pass@master-db:5432/neo"
  replica_urls: "postgresql://user:pass@replica1:5432/neo,postgresql://user:pass@replica2:5432/neo"
```

**Connection Pooling**:
```python
# Database connection pooling
DATABASE_CONFIG = {
    'pool_size': 20,
    'max_overflow': 30,
    'pool_timeout': 30,
    'pool_recycle': 3600,
    'pool_pre_ping': True
}
```

### **Caching Strategy**

**Redis Cluster**:
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: redis-config
  namespace: neo-framework
data:
  redis.conf: |
    cluster-enabled yes
    cluster-config-file nodes.conf
    cluster-node-timeout 5000
    appendonly yes
```

**Cache Configuration**:
```python
# Cache configuration
CACHE_CONFIG = {
    'default_ttl': 3600,
    'max_connections': 100,
    'retry_on_timeout': True,
    'socket_keepalive': True,
    'socket_keepalive_options': {}
}
```

## [STATS] Monitoring and Maintenance

### **Monitoring Stack**

**Prometheus Configuration**:
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: prometheus-config
  namespace: monitoring
data:
  prometheus.yml: |
    global:
      scrape_interval: 15s
    scrape_configs:
    - job_name: 'neo-framework'
      static_configs:
      - targets: ['neo-core-service:8000', 'neo-parser-service:8001']
```

**Grafana Dashboard**:
```json
{
  "dashboard": {
    "title": "NEO Framework Dashboard",
    "panels": [
      {
        "title": "Request Rate",
        "type": "graph",
        "targets": [
          {
            "expr": "rate(http_requests_total[5m])",
            "legendFormat": "{{service}}"
          }
        ]
      }
    ]
  }
}
```

### **Logging Configuration**

**ELK Stack**:
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: elasticsearch-config
  namespace: logging
data:
  elasticsearch.yml: |
    cluster.name: neo-framework
    node.name: neo-node-1
    network.host: 0.0.0.0
    discovery.type: single-node
```

**Log Aggregation**:
```python
# Logging configuration
LOGGING_CONFIG = {
    'version': 1,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level': 'INFO'
        },
        'file': {
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': '/app/logs/neo-framework.log',
            'maxBytes': 10485760,
            'backupCount': 5
        }
    },
    'loggers': {
        'neo_framework': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
            'propagate': False
        }
    }
}
```

### **Health Checks**

**Liveness Probe**:
```yaml
livenessProbe:
  httpGet:
    path: /health
    port: 8000
  initialDelaySeconds: 30
  periodSeconds: 10
  timeoutSeconds: 5
  failureThreshold: 3
```

**Readiness Probe**:
```yaml
readinessProbe:
  httpGet:
    path: /ready
    port: 8000
  initialDelaySeconds: 5
  periodSeconds: 5
  timeoutSeconds: 3
  failureThreshold: 3
```

### **Backup Strategy**

**Database Backup**:
```bash
# PostgreSQL backup
pg_dump -h localhost -U user -d neo_framework > backup_$(date +%Y%m%d_%H%M%S).sql

# Automated backup script
#!/bin/bash
BACKUP_DIR="/backups"
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump -h $DB_HOST -U $DB_USER -d $DB_NAME > $BACKUP_DIR/backup_$DATE.sql
aws s3 cp $BACKUP_DIR/backup_$DATE.sql s3://neo-framework-backups/
```

**Configuration Backup**:
```bash
# Backup Kubernetes configurations
kubectl get all -n neo-framework -o yaml > neo-framework-backup.yaml
kubectl get configmaps -n neo-framework -o yaml > neo-configmaps-backup.yaml
kubectl get secrets -n neo-framework -o yaml > neo-secrets-backup.yaml
```

## [FIX] Troubleshooting

### **Common Issues**

**Service Won't Start**:
```bash
# Check service logs
kubectl logs -n neo-framework deployment/neo-core

# Check service status
kubectl get pods -n neo-framework
kubectl describe pod neo-core-xxx -n neo-framework

# Check resource usage
kubectl top pods -n neo-framework
```

**Database Connection Issues**:
```bash
# Test database connectivity
kubectl exec -it neo-core-xxx -n neo-framework -- python -c "
import psycopg2
conn = psycopg2.connect('postgresql://user:pass@db:5432/neo')
print('Database connected successfully')
"

# Check database logs
kubectl logs -n neo-framework deployment/postgres
```

**Memory Issues**:
```bash
# Check memory usage
kubectl top pods -n neo-framework
kubectl describe pod neo-core-xxx -n neo-framework

# Check for memory leaks
kubectl exec -it neo-core-xxx -n neo-framework -- python -c "
import psutil
print(f'Memory usage: {psutil.virtual_memory().percent}%')
"
```

### **Debug Commands**

**Service Debugging**:
```bash
# Get service details
kubectl get svc -n neo-framework
kubectl describe svc neo-core-service -n neo-framework

# Port forward for local access
kubectl port-forward -n neo-framework svc/neo-core-service 8000:8000

# Execute commands in pod
kubectl exec -it neo-core-xxx -n neo-framework -- /bin/bash
```

**Network Debugging**:
```bash
# Test service connectivity
kubectl run debug --image=busybox -it --rm -- nslookup neo-core-service.neo-framework.svc.cluster.local

# Check DNS resolution
kubectl exec -it neo-core-xxx -n neo-framework -- nslookup kubernetes.default
```

### **Performance Debugging**

**CPU Profiling**:
```python
# CPU profiling
import cProfile
import pstats

def profile_function():
    # Your code here
    pass

cProfile.run('profile_function()', 'profile_output.prof')
stats = pstats.Stats('profile_output.prof')
stats.sort_stats('cumulative').print_stats(10)
```

**Memory Profiling**:
```python
# Memory profiling
import memory_profiler

@memory_profiler.profile
def memory_intensive_function():
    # Your code here
    pass
```

## 🔒 Security Considerations

### **Network Security**

**Network Policies**:
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: neo-network-policy
  namespace: neo-framework
spec:
  podSelector:
    matchLabels:
      app: neo-framework
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          name: neo-framework
    ports:
    - protocol: TCP
      port: 8000
  egress:
  - to:
    - namespaceSelector:
        matchLabels:
          name: neo-framework
    ports:
    - protocol: TCP
      port: 5432
```

**TLS Configuration**:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: neo-tls
  namespace: neo-framework
type: kubernetes.io/tls
data:
  tls.crt: <base64-encoded-cert>
  tls.key: <base64-encoded-key>
```

### **Access Control**

**RBAC Configuration**:
```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: neo-framework-admin
rules:
- apiGroups: [""]
  resources: ["pods", "services", "configmaps", "secrets"]
  verbs: ["get", "list", "watch", "create", "update", "patch", "delete"]
- apiGroups: ["apps"]
  resources: ["deployments", "replicasets"]
  verbs: ["get", "list", "watch", "create", "update", "patch", "delete"]
```

**Pod Security Policy**:
```yaml
apiVersion: policy/v1beta1
kind: PodSecurityPolicy
metadata:
  name: neo-psp
spec:
  privileged: false
  allowPrivilegeEscalation: false
  requiredDropCapabilities:
    - ALL
  volumes:
    - 'configMap'
    - 'emptyDir'
    - 'projected'
    - 'secret'
    - 'downwardAPI'
    - 'persistentVolumeClaim'
  runAsUser:
    rule: 'MustRunAsNonRoot'
  seLinux:
    rule: 'RunAsAny'
  fsGroup:
    rule: 'RunAsAny'
```

### **Data Security**

**Encryption at Rest**:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: neo-encryption-key
  namespace: neo-framework
type: Opaque
data:
  encryption-key: <base64-encoded-key>
```

**Data Anonymization**:
```python
# Data anonymization
import hashlib

def anonymize_data(data):
    return hashlib.sha256(data.encode()).hexdigest()[:16]
```

---

**NEO Framework - Deployment Guide**  
*Comprehensive deployment guide for all environments and scenarios*
