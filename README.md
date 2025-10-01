# NEO Framework

Универсальный AI-фреймворк для автоматизации тестирования с поддержкой Python+Selenium и JavaScript+Playwright.

## 🚀 Возможности

- **AI-анализ** веб-приложений и документации
- **Автоматическая генерация** тестов на разных стеках
- **Парсинг** HTML, CSS, JavaScript, API, документов
- **Поддержка** Python+Selenium и JavaScript+Playwright
- **CI/CD интеграция** (GitHub Actions, Jenkins, GitLab CI)
- **Allure отчетность** с полным мониторингом

## 🏗️ Архитектура

Микросервисная архитектура из 5 сервисов:

- **neo-core** - AI ядро для анализа и принятия решений
- **neo-parser** - парсинг веб-приложений и документации
- **neo-generator** - генерация тестов на разных стеках
- **neo-runner** - выполнение тестов
- **neo-ci** - интеграция с CI/CD пайплайнами

## 🚀 Быстрый старт

### 1. Клонирование репозитория

```bash
git clone <repository-url>
cd NEO
```

### 2. Настройка конфигурации

```bash
# Скопируйте пример локальной конфигурации
cp .neo/local.yaml.example .neo/local.yaml

# Отредактируйте конфигурацию
nano .neo/local.yaml
```

### 3. Запуск локальной разработки

```bash
# Запуск всех сервисов
docker-compose up

# Или запуск конкретного сервиса
docker-compose up neo-core
```

### 4. Использование

```bash
# Анализ проекта
curl -X POST "http://localhost:8000/analyze-project" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com",
    "name": "Example Project",
    "settings": {"parsing_level": "deep"}
  }'

# Парсинг веб-приложения
curl -X POST "http://localhost:8001/parse-web" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com",
    "parse_level": "deep"
  }'

# Генерация тестов
curl -X POST "http://localhost:8002/generate-tests" \
  -H "Content-Type: application/json" \
  -d '{
    "stack": "python",
    "test_type": "e2e",
    "data": {"project_name": "Example", "test_scenarios": []}
  }'
```

## 📁 Структура проекта

```
NEO/
├── neo-core/              # AI ядро (приватный)
├── neo-parser/            # Парсинг (приватный)
├── neo-generator/         # Генерация тестов (приватный)
├── neo-runner/            # Выполнение тестов (открытый)
├── neo-ci/                # CI/CD интеграция (открытый)
├── .neo/                  # Конфигурация
│   ├── global.yaml        # Глобальные настройки
│   ├── project.yaml       # Настройки проекта
│   └── local.yaml.example # Пример локальной конфигурации
├── docker-compose.yml     # Локальная разработка
└── docs/                  # Документация
```

## ⚙️ Конфигурация

### Иерархия конфигов

1. **global.yaml** - глобальные настройки (в репозитории)
2. **project.yaml** - настройки проекта (в репозитории)
3. **local.yaml** - локальные настройки (gitignored)
4. **core-token.yaml** - токены доступа (gitignored)

### Пример конфигурации

```yaml
# .neo/project.yaml
project:
  name: "my-project"
  url: "https://myapp.com"
  description: "My awesome app"

parsing:
  level: "deep"
  include_javascript: true
  include_css: true

test_generation:
  stack: "python"  # или "javascript"
  test_types: ["e2e", "api", "load"]
```

## 🔒 Безопасность

- **Core сервисы** в приватных репозиториях
- **Docker + Private Registry** для защиты
- **Токены** в gitignored файлах
- **Локальное выполнение** без утечки данных

## 📊 Отчетность

- **Allure Framework** для детальных отчетов
- **Скриншоты** при падениях тестов
- **Логи консоли** браузера
- **Network трафик** для отладки
- **Метрики производительности**

## 🛠️ Разработка

### Требования

- Docker & Docker Compose
- Python 3.11+
- Node.js 18+ (для JS тестов)

### Запуск тестов

```bash
# Python тесты
cd neo-core
pytest

# JavaScript тесты
cd neo-runner
npm test
```

### Линтинг

```bash
# Python
black .
isort .

# JavaScript
npm run lint
```

## 📈 Roadmap

- [x] **Фаза 1**: Инфраструктура и базовые сервисы
- [ ] **Фаза 2**: MVP Core сервиса с AI логикой
- [ ] **Фаза 3**: Расширенный парсинг документов
- [ ] **Фаза 4**: Продвинутая генерация тестов
- [ ] **Фаза 5**: CI/CD интеграция
- [ ] **Фаза 6**: Оптимизация и масштабирование

## 🤝 Вклад в проект

1. Fork репозитория
2. Создайте feature branch
3. Внесите изменения
4. Создайте Pull Request

## 📄 Лицензия

MIT License - см. [LICENSE](LICENSE) файл.

## 📞 Поддержка

- GitHub Issues для багов и feature requests
- Discussions для вопросов и обсуждений
- Wiki для документации

---

**NEO Framework** - делаем автоматизацию тестирования простой и быстрой! 🚀
