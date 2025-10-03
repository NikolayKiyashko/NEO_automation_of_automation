# 🚀 NEO Framework - Quick Start Guide

## Быстрый старт

### 1. Запуск инфраструктуры
```bash
# Запуск всех сервисов
docker-compose up -d

# Ожидание запуска (30 секунд)
sleep 30

# Проверка здоровья сервисов
python quick_health_check.py
```

### 2. Запуск интерактивного workflow
```bash
python follow_the_white_rabbit.py
```

### 3. Следование инструкциям
- Выберите тип workflow (new/existing)
- Введите URL сайта для анализа
- Укажите дополнительные данные (опционально)
- Дождитесь завершения процесса

## Что создается

### 📁 Структура фреймворка
```
generated_framework/
├── src/
│   ├── config/          # Конфигурация
│   ├── pages/           # Page Object Model
│   ├── locators/        # Локаторы
│   └── utils/           # Утилиты
├── tests/
│   ├── conftest.py      # Pytest конфигурация
│   ├── test_login.py    # Тесты логина
│   └── test_homepage.py # Тесты главной страницы
├── config/              # Конфигурации окружений
├── requirements.txt     # Зависимости Python
└── setup.py            # Установка пакета
```

### 🧪 Запуск тестов
```bash
cd generated_framework
pip install -r requirements.txt
pytest tests/ -v
```

## Возможности

### ✅ Что работает
- **Парсинг веб-сайтов** - Stealth режим, обход защиты
- **Генерация фреймворков** - Enterprise-grade тестовые фреймворки
- **Page Object Model** - Современная архитектура тестов
- **Множественные браузеры** - Chrome, Firefox, Safari
- **Параллельное выполнение** - Быстрые тесты
- **Отчеты Allure** - Красивые отчеты
- **Docker поддержка** - Контейнеризация
- **CI/CD интеграция** - GitHub Actions, GitLab CI

### 🔧 Технические детали
- **Микросервисы** - 5 независимых сервисов
- **Docker Compose** - Легкое развертывание
- **Jinja2 шаблоны** - Гибкая генерация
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

### Управление сервисами
```bash
# Запуск
docker-compose up -d

# Остановка
docker-compose down

# Перезапуск
docker-compose restart

# Логи
docker-compose logs [service_name]
```

### Проверка здоровья
```bash
# Быстрая проверка
python quick_health_check.py

# Детальная проверка
curl http://localhost:8000/health
```

## Troubleshooting

### Проблемы с запуском
1. Убедитесь, что Docker запущен
2. Проверьте, что порты 8000-8004, 4444, 5050 свободны
3. Запустите `docker-compose down && docker-compose up -d`

### Проблемы с генерацией
1. Проверьте логи: `docker-compose logs neo-generator`
2. Убедитесь, что все сервисы здоровы
3. Перезапустите генератор: `docker-compose restart neo-generator`

## Поддержка

- 📖 **Документация**: `docs/` директория
- 🐛 **Issues**: GitHub Issues
- 💬 **Обсуждения**: GitHub Discussions

---

**NEO Framework** - Enterprise Test Automation Framework
*"Follow the white rabbit..." - Enter the Matrix of Test Automation* 🐰
