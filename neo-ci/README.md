# NEO CI/CD Service

Сервис для интеграции с CI/CD пайплайнами.

## Описание

NEO CI - это сервис, который:
- Создает GitHub Actions workflows
- Генерирует Jenkins pipelines
- Настраивает GitLab CI
- Интегрируется с Allure Server

## Архитектура

- **FastAPI** - веб-фреймворк
- **YAML** - конфигурация пайплайнов
- **Docker** - контейнеризация

## Использование

```bash
# Локальная разработка
docker-compose up neo-ci

# Генерация CI конфигурации
curl -X POST "http://localhost:8004/generate-ci" \
  -H "Content-Type: application/json" \
  -d '{"platform": "github", "project_config": {...}}'
```
