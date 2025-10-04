# Поддерживаемые форматы данных на входной точке NEO Framework

## 🎯 **Входная точка: NEO-Core Service (Port 8000)**

### **Главный endpoint:**
```
POST /comprehensive-analysis
```

## 📋 **Полный список поддерживаемых данных:**

### **1. ОБЯЗАТЕЛЬНЫЕ данные:**

#### **1.1 Target URL**
- **Тип**: String
- **Формат**: HTTP/HTTPS URL
- **Пример**: `https://example.com`
- **Валидация**: Должен быть валидным HTTP/HTTPS URL
- **Обработка**: Используется NEO-Parser для анализа сайта

#### **1.2 Parser Data** (от NEO-Parser)
- **Тип**: Dict[str, Any]
- **Источник**: Результат работы NEO-Parser
- **Структура**:
```json
{
  "core_service_data": {
    "crawl_results": {...},
    "parse_results": {...},
    "performance_metrics": {...}
  }
}
```

### **2. ОПЦИОНАЛЬНЫЕ данные:**

#### **2.1 Test Credentials**
- **Тип**: Object
- **Формат**: JSON
- **Назначение**: Учетные данные для аутентифицированного тестирования
- **Структура**:
```json
{
  "username": "test@example.com",
  "password": "testpassword123",
  "login_url": "https://example.com/login",
  "auth_type": "form|oauth|api_key",
  "additional_fields": {...}
}
```

#### **2.2 User Documentation**
- **Тип**: Dict[str, Any]
- **Назначение**: Пользовательская документация для анализа
- **Поддерживаемые форматы**:

##### **2.2.1 Аналитическая документация**
- **Тип**: String (Path or URL)
- **Форматы**: PDF, DOCX, DOC, TXT, MD
- **Примеры**:
  - Локальный файл: `/path/to/analytical_docs.pdf`
  - Удаленный URL: `https://docs.example.com/analysis`

##### **2.2.2 Техническая документация**
- **Тип**: String (Path or URL)
- **Форматы**: PDF, DOCX, DOC, TXT, MD, XLSX, XLS
- **Примеры**:
  - Локальный файл: `/path/to/technical_specs.pdf`
  - Удаленный URL: `https://docs.example.com/technical`

##### **2.2.3 Тестовая документация**
- **Тип**: String (Path or URL)
- **Форматы**: XLSX, XLS, CSV, PDF, DOCX, TXT, MD
- **Примеры**:
  - Локальный файл: `/path/to/test_cases.xlsx`
  - Удаленный URL: `https://docs.example.com/tests`

#### **2.3 Test Data**
- **Тип**: Dict[str, Any] или String (Path)
- **Назначение**: Тестовые данные для параметризации
- **Поддерживаемые форматы**:

##### **2.3.1 JSON**
- **Формат**: `.json`
- **Пример**:
```json
{
  "users": [
    {"username": "test1", "password": "pass1"},
    {"username": "test2", "password": "pass2"}
  ],
  "test_configs": {...}
}
```

##### **2.3.2 CSV**
- **Формат**: `.csv`
- **Пример**:
```csv
username,password,role
test1,pass1,user
test2,pass2,admin
```

##### **2.3.3 Excel**
- **Форматы**: `.xlsx`, `.xls`
- **Пример**: Таблицы с тестовыми данными

##### **2.3.4 Text**
- **Формат**: `.txt`
- **Пример**: Простые текстовые данные

#### **2.4 Design Tool URL**
- **Тип**: String
- **Формат**: URL
- **Назначение**: Ссылка на дизайн-инструмент
- **Примеры**:
  - Figma: `https://figma.com/file/abc123/design`
  - Sketch: `https://sketch.com/file/abc123`
  - Adobe XD: `https://xd.adobe.com/view/abc123`

#### **2.5 Project Configuration**
- **Тип**: Dict[str, Any]
- **Назначение**: Настройки проекта
- **Структура**:
```json
{
  "project_name": "My Project",
  "framework_type": "python_selenium|javascript_playwright",
  "test_types": ["e2e", "api", "unit", "load", "security"],
  "browsers": ["chrome", "firefox", "safari"],
  "parallel_execution": true,
  "ci_cd": "github_actions|gitlab_ci|jenkins"
}
```

#### **2.6 Business Context**
- **Тип**: Dict[str, Any]
- **Назначение**: Бизнес-контекст приложения
- **Структура**:
```json
{
  "business_domain": "e-commerce|finance|healthcare|education",
  "user_personas": [...],
  "critical_flows": [...],
  "business_rules": [...],
  "compliance_requirements": [...]
}
```

#### **2.7 Technology Stack**
- **Тип**: Dict[str, Any]
- **Назначение**: Технологический стек приложения
- **Структура**:
```json
{
  "frontend": ["react", "vue", "angular"],
  "backend": ["node.js", "python", "java"],
  "database": ["postgresql", "mysql", "mongodb"],
  "frameworks": [...],
  "libraries": [...]
}
```

#### **2.8 Team Information**
- **Тип**: Dict[str, Any]
- **Назначение**: Информация о команде
- **Структура**:
```json
{
  "team_size": "small|medium|large",
  "skills": ["python", "javascript", "selenium", "playwright"],
  "experience_level": "junior|middle|senior",
  "timeline": "1-3 months|3-6 months|6+ months",
  "budget": "low|medium|high"
}
```

#### **2.9 Constraints**
- **Тип**: Dict[str, Any]
- **Назначение**: Ограничения и требования
- **Структура**:
```json
{
  "performance_requirements": {...},
  "security_requirements": {...},
  "compatibility_requirements": {...},
  "resource_limitations": {...}
}
```

## 📁 **Поддерживаемые форматы файлов:**

### **Документация:**
| Формат | Расширение | Описание | Поддержка |
|--------|------------|----------|-----------|
| PDF | `.pdf` | PDF документы | ✅ Полная |
| Word | `.docx`, `.doc` | Word документы | ✅ Полная |
| Excel | `.xlsx`, `.xls` | Excel таблицы | ✅ Полная |
| CSV | `.csv` | CSV файлы | ✅ Полная |
| Text | `.txt` | Текстовые файлы | ✅ Полная |
| Markdown | `.md` | Markdown документы | ✅ Полная |

### **Тестовые данные:**
| Формат | Расширение | Описание | Поддержка |
|--------|------------|----------|-----------|
| JSON | `.json` | JSON данные | ✅ Полная |
| CSV | `.csv` | CSV данные | ✅ Полная |
| Excel | `.xlsx`, `.xls` | Excel данные | ✅ Полная |
| YAML | `.yaml`, `.yml` | YAML конфигурации | ✅ Полная |
| XML | `.xml` | XML данные | ✅ Частичная |
| Properties | `.properties` | Properties файлы | ✅ Частичная |

### **Конфигурации:**
| Формат | Расширение | Описание | Поддержка |
|--------|------------|----------|-----------|
| YAML | `.yaml`, `.yml` | YAML конфигурации | ✅ Полная |
| JSON | `.json` | JSON конфигурации | ✅ Полная |
| INI | `.ini` | INI файлы | ✅ Частичная |
| ENV | `.env` | Environment файлы | ✅ Частичная |

## 🔧 **Технические детали обработки:**

### **Document Parser (neo-parser/document_parser.py):**
```python
supported_formats = {
    ".pdf": self._parse_pdf,
    ".docx": self._parse_docx,
    ".doc": self._parse_docx,
    ".xlsx": self._parse_excel,
    ".xls": self._parse_excel,
    ".csv": self._parse_csv,
    ".txt": self._parse_text,
    ".md": self._parse_markdown,
}
```

### **API Endpoints для разных типов данных:**

#### **1. Comprehensive Analysis**
```
POST /comprehensive-analysis
```
- **Входные данные**: parser_data, user_documentation, test_data
- **Назначение**: Полный анализ сайта с интеграцией документации

#### **2. Project Analysis**
```
POST /analyze-project
```
- **Входные данные**: ProjectConfig
- **Назначение**: Анализ проекта и генерация тестового плана

#### **3. Web App Analysis**
```
POST /analyze-web-app
```
- **Входные данные**: WebAppAnalysisRequest
- **Назначение**: Анализ веб-приложения

#### **4. Test Strategy Generation**
```
POST /generate-test-strategy
```
- **Входные данные**: TestStrategyRequest
- **Назначение**: Генерация тестовой стратегии

#### **5. Framework Recommendation**
```
POST /recommend-frameworks
```
- **Входные данные**: FrameworkRecommendationRequest
- **Назначение**: Рекомендации по фреймворкам

#### **6. Security Analysis**
```
POST /analyze-security
```
- **Входные данные**: SecurityAnalysisRequest
- **Назначение**: Анализ безопасности

## 🎯 **Пример полного запроса:**

```json
{
  "parser_data": {
    "core_service_data": {
      "crawl_results": {...},
      "parse_results": {...}
    }
  },
  "user_documentation": {
    "analytical_docs": "/path/to/analysis.pdf",
    "technical_docs": "/path/to/technical.xlsx",
    "test_docs": "/path/to/tests.md"
  },
  "test_data": {
    "users": "/path/to/users.json",
    "configs": "/path/to/configs.yaml"
  },
  "project_config": {
    "name": "My Test Project",
    "framework": "python_selenium",
    "test_types": ["e2e", "api"]
  },
  "business_context": {
    "domain": "e-commerce",
    "critical_flows": ["login", "checkout"]
  },
  "technology_stack": {
    "frontend": ["react"],
    "backend": ["node.js"]
  }
}
```

## 🚨 **Ограничения и валидация:**

### **Размеры файлов:**
- **PDF**: до 50 MB
- **Excel**: до 25 MB
- **JSON/CSV**: до 10 MB
- **Text/Markdown**: до 5 MB

### **URL валидация:**
- Должны быть доступными
- Должны возвращать валидный контент
- Поддерживается HTTP/HTTPS

### **Файловые пути:**
- Должны существовать
- Должны быть читаемыми
- Поддерживаются абсолютные и относительные пути

## 🎉 **Заключение:**

NEO-Core поддерживает **широкий спектр форматов данных** для максимальной гибкости интеграции:

- **8 форматов документов** (PDF, Word, Excel, CSV, Text, Markdown)
- **6 форматов тестовых данных** (JSON, CSV, Excel, YAML, XML, Properties)
- **4 формата конфигураций** (YAML, JSON, INI, ENV)
- **6 типов API endpoints** для разных сценариев использования
- **Гибкая структура** входных данных с обязательными и опциональными полями

Это обеспечивает **максимальную совместимость** с существующими системами и документацией пользователей.
