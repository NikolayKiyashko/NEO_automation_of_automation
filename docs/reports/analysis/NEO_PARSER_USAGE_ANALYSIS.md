# Папка neo-parser - Анализ использования

## 📁 **Что это за папка:**

### **Назначение:**
`neo-parser` - это **Docker-сервис** для парсинга веб-сайтов и документов в NEO Framework. Он является **активной частью архитектуры**.

### **Функциональность:**
- **Web Parsing** - парсинг веб-страниц с stealth возможностями
- **Document Parsing** - обработка PDF, DOCX, XLSX, CSV файлов
- **Stealth Crawling** - обход антибот защиты
- **Data Extraction** - извлечение элементов, форм, API endpoints
- **Intelligence Synthesis** - анализ безопасности и производительности

## ✅ **Как используется:**

### **1. Docker Compose Integration**
```yaml
# docker-compose.yml
neo-parser:
  build:
    context: ./neo-parser
    dockerfile: Dockerfile
  ports:
    - "8001:8001"  # ✅ Активный порт
  volumes:
    - ./neo-parser:/app
    - ./data:/app/data
    - ./logs:/app/logs
```

### **2. Health Check Integration**
```python
# scripts/system/quick_health_check.py
SERVICES = {
    "neo-parser": "http://localhost:8001",  # ✅ Проверяется
}
```

### **3. Service Communication**
```python
# local_services/neo-core/env.example
NEO_PARSER_URL=http://localhost:8001  # ✅ Используется

# local_services/neo-generator/env.example  
NEO_PARSER_URL=http://localhost:8001  # ✅ Используется
```

### **4. Workflow Integration**
```bash
# README.md workflow
# 1. Parse website with NEO-Parser  # ✅ Шаг 1
# 2. Analyze with NEO-Core
# 3. Generate framework with NEO-Generator
# 4. Run tests via Selenium Hub
```

### **5. API Endpoints**
```python
# neo-parser/main.py - FastAPI приложение
app = FastAPI(
    title="NEO Parser Service",
    description="Web application and documentation parsing service",
    version="0.1.0",
)
```

## 🏗️ **Архитектурная роль:**

### **В текущей архитектуре NEO Framework:**
```
┌─────────────────────────────────────────────────────────────────┐
│                        NEO Framework                            │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │
│  │   NEO-Core  │  │ NEO-Parser  │  │NEO-Generator│              │
│  │   (Port     │  │   (Port     │  │   (Port     │              │
│  │    8000)    │  │    8001)    │  │    8002)    │              │
│  │  (Local)    │  │  (Docker)   │  │  (Local)    │              │
│  └─────────────┘  └─────────────┘  └─────────────┘              │
```

### **Workflow:**
1. **NEO-Parser** (Docker) - парсит веб-сайт
2. **NEO-Core** (Local) - анализирует данные от парсера
3. **NEO-Generator** (Local) - генерирует тестовый фреймворк

## 📊 **Содержимое папки:**

### **Основные файлы:**
```
neo-parser/
├── main.py                    # ✅ FastAPI приложение
├── main_unified.py            # ✅ Unified crawler-parser
├── Dockerfile                 # ✅ Docker конфигурация
├── requirements.txt           # ✅ Зависимости
├── README.md                  # ✅ Документация
├── web_parser.py              # ✅ Web парсинг
├── document_parser.py         # ✅ Document парсинг
├── stealth_web_parser.py      # ✅ Stealth парсинг
├── unified_crawler_parser.py  # ✅ Unified система
├── data_adapter.py            # ✅ Интеграция с Core
└── test_*.py                  # ✅ Тестовые файлы
```

### **Тестовые файлы:**
- ✅ `test_api.py` - тестирование API
- ✅ `test_parser.py` - тестирование парсера
- ✅ `test_stealth_parser.py` - тестирование stealth
- ✅ `test_real_sites.py` - тестирование на реальных сайтах

## 🎯 **Статус в архитектуре:**

### **✅ АКТИВНО ИСПОЛЬЗУЕТСЯ:**
1. **Docker сервис** - запускается через docker-compose
2. **API сервис** - предоставляет REST API на порту 8001
3. **Health checks** - проверяется в quick_health_check.py
4. **Service communication** - используется NEO-Core и NEO-Generator
5. **Workflow integration** - первый шаг в NEO workflow

### **✅ ИНТЕГРИРОВАН:**
- С docker-compose.yml
- С health check системой
- С local_services через HTTP API
- С data/ и logs/ папками

## 📈 **Функциональность:**

### **Unified Crawler-Parser System:**
- **Reconnaissance** - разведка сайта
- **Data Extraction** - извлечение данных
- **Intelligence Synthesis** - анализ и рекомендации

### **Stealth Capabilities:**
- **Undetected ChromeDriver** - обход детекции
- **Anti-bot bypass** - обход защиты
- **Realistic behavior** - имитация человека

### **Document Processing:**
- **PDF, DOCX, XLSX** - обработка документов
- **CSV, TXT, MD** - текстовые форматы
- **Structured extraction** - структурированное извлечение

## ✅ **ВЫВОД:**

### **Папка `neo-parser` НУЖНА и активно используется:**

1. **✅ Ключевой сервис** - один из 3 основных сервисов NEO
2. **✅ Docker интеграция** - запускается через docker-compose
3. **✅ API сервис** - предоставляет REST API на порту 8001
4. **✅ Workflow интеграция** - первый шаг в NEO workflow
5. **✅ Service communication** - используется другими сервисами
6. **✅ Health monitoring** - проверяется в health checks
7. **✅ Активная разработка** - множество тестовых файлов

### **Рекомендация: ОСТАВИТЬ**

Папка `neo-parser` является **критически важной** частью NEO Framework и должна остаться.
