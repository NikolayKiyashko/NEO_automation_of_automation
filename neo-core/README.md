# NEO Core Service

Основной AI сервис для анализа требований и генерации тестов.

## Описание

NEO Core - это центральный сервис, который:
- Анализирует входные данные проекта
- Принимает решения о стратегии тестирования
- Координирует работу других сервисов
- Генерирует финальные тесты

## Архитектура

- **FastAPI** - веб-фреймворк
- **OpenAI API** - AI логика
- **LangChain** - работа с документацией
- **Docker** - контейнеризация

## Использование

```bash
# Локальная разработка
docker-compose up neo-core

# Продакшен
docker run --rm -v $(pwd):/output \
  -e GITHUB_TOKEN=your_token \
  ghcr.io/your-username/neo-core:latest \
  --project-url https://app.com \
  --output /output/tests
```

## Конфигурация

См. `.neo/` директорию для конфигурационных файлов.
