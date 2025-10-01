# NEO Parser Service

Сервис для парсинга веб-приложений, API и документации.

## Описание

NEO Parser - это сервис, который:
- Парсит веб-приложения (HTML, CSS, JavaScript)
- Обрабатывает документацию (PDF, Word, Excel)
- Извлекает API схемы (Swagger, OpenAPI)
- Анализирует дизайн-системы (Figma)

## Архитектура

- **FastAPI** - веб-фреймворк
- **BeautifulSoup** - HTML парсинг
- **Selenium** - JavaScript выполнение
- **LangChain** - обработка документов

## Использование

```bash
# Локальная разработка
docker-compose up neo-parser

# API вызов
curl -X POST "http://localhost:8001/parse-web" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'
```

## Поддерживаемые форматы

- **Веб**: HTML, CSS, JavaScript
- **Документы**: PDF, Word, Excel, CSV
- **API**: Swagger, OpenAPI, Postman
- **Дизайн**: Figma, Sketch
