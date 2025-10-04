# [START] NEO Framework - Quick Start Guide

## Быстрый старт

### 1. Start инфраструктуры
```bash
# Start всех serviceов
docker-compose up -d

# Ожидание startа (30 секунд)
sleep 30

# Check здоровья serviceов
python quick_health_check.py
```

### 2. Start интерактивного workflow
```bash
python follow_the_white_rabbit.py
```

### 3. Следование инструкциям
- Выберите тип workflow (new/existing)
- Введите URL сайта для analysisа
- Укажите дополнительные данные (опционально)
- Дождитесь completedия процесса

## Что создается

### 📁 Структура фреймворка
```
generated_framework/
├── src/
│   ├── config/          # Configuration
│   ├── pages/           # Page Object Model
│   ├── locators/        # Локаторы
│   └── utils/           # Утилиты
├── tests/
│   ├── conftest.py      # Pytest configuration
│   ├── test_login.py    # Тесты логина
│   └── test_homepage.py # Тесты главной страницы
├── config/              # Конфигурации окружений
├── requirements.txt     # Зависимости Python
└── setup.py            # Установка пакета
```

### 🧪 Start тестов
```bash
cd generated_framework
pip install -r requirements.txt
pytest tests/ -v
```

## Возможности

### [OK] Что работает
- **Parsing веб-сайтов** - Stealth режим, обход защиты
- **Generation фреймворков** - Enterprise-grade тестовые фреймворки
- **Page Object Model** - Современная архитектура тестов
- **Множественные браузеры** - Chrome, Firefox, Safari
- **Параллельное execution** - Быстрые тесты
- **Отчеты Allure** - Красивые отчеты
- **Docker поддержка** - Контейнеризация
- **CI/CD integration** - GitHub Actions, GitLab CI

### [FIX] Технические детали
- **Микроserviceы** - 5 независимых serviceов
- **Docker Compose** - Легкое deployment
- **Jinja2 шаблоны** - Гибкая generation
- **Selenium + Playwright** - Два фреймворка
- **Pytest** - Современный тестовый движок

## Архитектура

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   NEO-Core      │    │   NEO-Parser    │    │ NEO-Generator   │
│   (AI Analysis) │    │  (Web Parsing)  │    │ (Framework Gen) │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                    ┌─────────────────┐    ┌─────────────────┐
                    │   NEO-Runner    │    │     NEO-CI      │
                    │ (Test Execution)│    │  (CI/CD Integration)│
                    └─────────────────┘    └─────────────────┘
```

## Полезные команды

### Управление serviceами
```bash
# Start
docker-compose up -d

# Остановка
docker-compose down

# Переstart
docker-compose restart

# Логи
docker-compose logs [service_name]
```

### Check здоровья
```bash
# Быстрая check
python quick_health_check.py

# Детальная check
curl http://localhost:8000/health
```

## Troubleshooting

### Проблемы с startом
1. Убедитесь, что Docker запущен
2. Проверьте, что порты 8000-8004, 4444, 5050 свободны
3. Запустите `docker-compose down && docker-compose up -d`

### Проблемы с генерацией
1. Проверьте логи: `docker-compose logs neo-generator`
2. Убедитесь, что все serviceы здоровы
3. Перезапустите генератор: `docker-compose restart neo-generator`

## Поддержка

- 📖 **Документация**: `docs/` директория
- 🐛 **Issues**: GitHub Issues
- 💬 **Обсуждения**: GitHub Discussions

---

**NEO Framework** - Enterprise Test Automation Framework
*"Follow the white rabbit..." - Enter the Matrix of Test Automation* 🐰
