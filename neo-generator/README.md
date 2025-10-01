# NEO Generator Service

Сервис для генерации тестов на различных технологических стеках.

## Описание

NEO Generator - это сервис, который:
- Генерирует E2E тесты (Python+Selenium, JavaScript+Playwright)
- Создает API тесты (REST, GraphQL)
- Формирует нагрузочные тесты (Locust, K6)
- Генерирует тесты безопасности (OWASP ZAP)

## Архитектура

- **FastAPI** - веб-фреймворк
- **Jinja2** - шаблоны тестов
- **Pydantic** - валидация данных
- **Docker** - контейнеризация

## Использование

```bash
# Локальная разработка
docker-compose up neo-generator

# API вызов
curl -X POST "http://localhost:8002/generate-tests" \
  -H "Content-Type: application/json" \
  -d '{"stack": "python", "test_type": "e2e", "data": {...}}'
```

## Поддерживаемые стеки

- **Python**: Selenium + Pytest
- **JavaScript**: Playwright + Jest
- **API**: REST + GraphQL
- **Load**: Locust + K6
- **Security**: OWASP ZAP
