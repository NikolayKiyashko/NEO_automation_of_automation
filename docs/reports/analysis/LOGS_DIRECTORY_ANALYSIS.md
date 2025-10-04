# Папка logs - Анализ использования

## 📁 **Обнаруженные папки logs:**

### **1. Корневая папка `logs/`**
- **Статус**: ✅ **Пустая, но используется**
- **Назначение**: Логи NEO-Parser (Docker сервис)
- **Использование**: В `docker-compose.yml` маппится в контейнер neo-parser

```yaml
# docker-compose.yml
volumes:
  - ./logs:/app/logs  # Маппинг корневой logs/ в контейнер
```

### **2. Папка `data/logs/`**
- **Статус**: ✅ **Пустая, но готова к использованию**
- **Назначение**: Логи парсинга и сессий
- **Структура**: Часть общей структуры `data/`

### **3. Генерируемые папки `reports/logs/`**
- **Статус**: ✅ **Активно используется**
- **Назначение**: Логи тестовых фреймворков
- **Создается**: NEO-Generator в white_rabbit проектах

## 🔄 **Как используются папки logs:**

### **NEO-Parser (Docker)**
```bash
# Логи парсера сохраняются в:
./logs/neo-parser.log
```

### **NEO-Core (Local)**
```bash
# Логи core сервиса (планируется):
./logs/neo-core.log
```

### **NEO-Generator (Local)**
```bash
# Логи генератора (планируется):
./logs/neo-generator.log
```

### **Generated Frameworks (white_rabbit)**
```bash
# Логи тестов в каждом проекте:
white_rabbit/project_name/reports/logs/
├── orchestrator.log
├── test_execution.log
├── browser_console_logs.json
└── network_requests.json
```

## 📊 **Структура логирования:**

```
NEO Framework Logs:
├── logs/                    # Корневые логи сервисов
│   ├── neo-parser.log      # Парсер (Docker)
│   ├── neo-core.log        # Core (Local)
│   └── neo-generator.log   # Generator (Local)
├── data/logs/              # Данные парсинга
│   ├── crawl_sessions/     # Сессии краулинга
│   └── parse_results/      # Результаты парсинга
└── white_rabbit/*/reports/logs/  # Логи тестов
    ├── orchestrator.log    # Тестовый оркестратор
    ├── test_execution.log  # Выполнение тестов
    └── browser_logs/       # Логи браузера
```

## ✅ **Вывод:**

### **Папка `logs/` НУЖНА и используется:**
1. **NEO-Parser** - сохраняет логи в `./logs/`
2. **NEO-Core** - планирует логи в `./logs/`
3. **NEO-Generator** - планирует логи в `./logs/`
4. **Generated frameworks** - создают `reports/logs/`

### **Почему сейчас пустая:**
- Сервисы еще не запускались с логированием
- Логи создаются только при активном использовании
- Это нормальное поведение для лог-системы

### **Рекомендация:**
**ОСТАВИТЬ** папку `logs/` - она является частью архитектуры NEO Framework и используется всеми сервисами.
