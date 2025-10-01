# NEO Runner Service

Сервис для выполнения сгенерированных тестов.

## Описание

NEO Runner - это сервис, который:
- Выполняет E2E тесты (Python+Selenium, JavaScript+Playwright)
- Запускает API тесты
- Проводит нагрузочное тестирование
- Генерирует отчеты Allure

## Архитектура

- **FastAPI** - веб-фреймворк
- **Pytest** - Python тесты
- **Jest** - JavaScript тесты
- **Allure** - отчетность

## Использование

```bash
# Локальная разработка
docker-compose up neo-runner

# Запуск тестов
curl -X POST "http://localhost:8003/run-tests" \
  -H "Content-Type: application/json" \
  -d '{"test_path": "./tests", "stack": "python"}'
```
