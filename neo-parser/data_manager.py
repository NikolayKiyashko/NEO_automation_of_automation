"""
Менеджер данных для NEO Parser
Управляет путями и хранением результатов парсинга
"""

import os
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional


class DataManager:
    """Менеджер для организации хранения данных парсера"""

    def __init__(self, base_path: str = None):
        """
        Инициализация менеджера данных

        Args:
            base_path: Базовый путь для данных. Если None, использует ../data
        """
        if base_path is None:
            # Определяем базовый путь относительно папки neo-parser
            current_dir = Path(__file__).parent
            self.base_path = current_dir.parent / "data"
        else:
            self.base_path = Path(base_path)

        # Создаем структуру папок
        self._create_directory_structure()

        # Настраиваем логирование
        self._setup_logging()

    def _create_directory_structure(self):
        """Создание структуры папок для данных"""
        directories = [
            "parsing_results/sessions",
            "parsing_results/reports",
            "parsing_results/exports",
            "logs",
            "cache",
        ]

        for directory in directories:
            dir_path = self.base_path / directory
            dir_path.mkdir(parents=True, exist_ok=True)

    def _setup_logging(self):
        """Настройка логирования в файл"""
        log_file = (
            self.base_path / "logs" / f"parser_{datetime.now().strftime('%Y%m%d')}.log"
        )

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            handlers=[
                logging.FileHandler(log_file, encoding="utf-8"),
                logging.StreamHandler(),
            ],
        )

        self.logger = logging.getLogger(__name__)

    def get_session_path(self, date: str = None) -> Path:
        """
        Получить путь для сессии парсинга

        Args:
            date: Дата в формате YYYY-MM-DD. Если None, используется текущая дата

        Returns:
            Path: Путь к папке сессии
        """
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")

        session_path = self.base_path / "parsing_results" / "sessions" / date

        # Проверяем, не существует ли файл с таким именем
        if session_path.exists() and session_path.is_file():
            # Удаляем файл, если он существует
            session_path.unlink()

        session_path.mkdir(parents=True, exist_ok=True)

        return session_path

    def get_results_filename(self, session_id: str = None, date: str = None) -> Path:
        """
        Получить имя файла для результатов парсинга

        Args:
            session_id: ID сессии
            date: Дата сессии

        Returns:
            Path: Полный путь к файлу результатов
        """
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")

        if session_id is None:
            timestamp = datetime.now().strftime("%H%M%S")
            session_id = f"session_{timestamp}"

        session_path = self.get_session_path(date)
        filename = f"{session_id}_results.json"

        return session_path / filename

    def save_parsing_results(
        self, results: Dict[str, Any], filename: str = None
    ) -> Path:
        """
        Сохранить результаты парсинга

        Args:
            results: Результаты парсинга
            filename: Имя файла (опционально)

        Returns:
            Path: Путь к сохраненному файлу
        """
        if filename is None:
            # Извлекаем session_id из результатов
            session_info = results.get("session_info", {})
            session_id = session_info.get(
                "session_id", f"session_{int(datetime.now().timestamp())}"
            )
            filename = self.get_results_filename(session_id)
        else:
            filename = Path(filename)
            if not filename.is_absolute():
                filename = self.get_session_path() / filename

        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(results, f, ensure_ascii=False, indent=2)

            self.logger.info(f"Результаты сохранены: {filename}")
            return filename

        except Exception as e:
            self.logger.error(f"Ошибка сохранения результатов: {e}")
            raise

    def save_report(self, report_data: Dict[str, Any], report_name: str) -> Path:
        """
        Сохранить аналитический отчет

        Args:
            report_data: Данные отчета
            report_name: Имя отчета

        Returns:
            Path: Путь к сохраненному отчету
        """
        reports_path = self.base_path / "parsing_results" / "reports"
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = reports_path / f"{report_name}_{timestamp}.json"

        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(report_data, f, ensure_ascii=False, indent=2)

            self.logger.info(f"Отчет сохранен: {filename}")
            return filename

        except Exception as e:
            self.logger.error(f"Ошибка сохранения отчета: {e}")
            raise

    def export_to_csv(self, results: Dict[str, Any], export_name: str = None) -> Path:
        """
        Экспорт результатов в CSV

        Args:
            results: Результаты парсинга
            export_name: Имя экспорта

        Returns:
            Path: Путь к CSV файлу
        """
        import csv

        if export_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_name = f"parsing_export_{timestamp}"

        exports_path = self.base_path / "parsing_results" / "exports"
        csv_file = exports_path / f"{export_name}.csv"

        try:
            tests = results.get("tests", {})

            with open(csv_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)

                # Заголовки
                headers = [
                    "test_name",
                    "url",
                    "success",
                    "method_used",
                    "duration",
                    "title",
                    "domain",
                    "page_size",
                    "forms_count",
                    "buttons_count",
                    "links_count",
                    "inputs_count",
                    "api_endpoints_count",
                ]
                writer.writerow(headers)

                # Данные
                for test_name, test_data in tests.items():
                    analysis = test_data.get("analysis", {})
                    elements_count = analysis.get("elements_count", {})

                    row = [
                        test_name,
                        test_data.get("url", ""),
                        test_data.get("success", False),
                        test_data.get("method_used", ""),
                        test_data.get("duration", 0),
                        analysis.get("title", ""),
                        analysis.get("domain", ""),
                        analysis.get("page_size", 0),
                        elements_count.get("forms", 0),
                        elements_count.get("buttons", 0),
                        elements_count.get("links", 0),
                        elements_count.get("inputs", 0),
                        analysis.get("api_endpoints", 0),
                    ]
                    writer.writerow(row)

            self.logger.info(f"CSV экспорт сохранен: {csv_file}")
            return csv_file

        except Exception as e:
            self.logger.error(f"Ошибка экспорта в CSV: {e}")
            raise

    def get_cache_path(self, cache_key: str) -> Path:
        """
        Получить путь для кеша

        Args:
            cache_key: Ключ кеша

        Returns:
            Path: Путь к файлу кеша
        """
        cache_path = self.base_path / "cache"
        return cache_path / f"{cache_key}.json"

    def save_to_cache(self, cache_key: str, data: Any, ttl_hours: int = 24) -> Path:
        """
        Сохранить данные в кеш

        Args:
            cache_key: Ключ кеша
            data: Данные для кеширования
            ttl_hours: Время жизни кеша в часах

        Returns:
            Path: Путь к файлу кеша
        """
        cache_file = self.get_cache_path(cache_key)

        cache_data = {
            "timestamp": datetime.now().isoformat(),
            "ttl_hours": ttl_hours,
            "data": data,
        }

        try:
            with open(cache_file, "w", encoding="utf-8") as f:
                json.dump(cache_data, f, ensure_ascii=False, indent=2)

            return cache_file

        except Exception as e:
            self.logger.error(f"Ошибка сохранения в кеш: {e}")
            raise

    def load_from_cache(self, cache_key: str) -> Optional[Any]:
        """
        Загрузить данные из кеша

        Args:
            cache_key: Ключ кеша

        Returns:
            Any: Данные из кеша или None если кеш устарел/не найден
        """
        cache_file = self.get_cache_path(cache_key)

        if not cache_file.exists():
            return None

        try:
            with open(cache_file, "r", encoding="utf-8") as f:
                cache_data = json.load(f)

            # Проверяем TTL
            cache_time = datetime.fromisoformat(cache_data["timestamp"])
            ttl_hours = cache_data.get("ttl_hours", 24)

            if (datetime.now() - cache_time).total_seconds() > ttl_hours * 3600:
                # Кеш устарел
                cache_file.unlink()  # Удаляем устаревший кеш
                return None

            return cache_data["data"]

        except Exception as e:
            self.logger.error(f"Ошибка загрузки из кеша: {e}")
            return None

    def cleanup_old_files(self, days_to_keep: int = 30):
        """
        Очистка старых файлов

        Args:
            days_to_keep: Количество дней для хранения файлов
        """
        from datetime import timedelta

        cutoff_date = datetime.now() - timedelta(days=days_to_keep)

        # Очистка старых сессий
        sessions_path = self.base_path / "parsing_results" / "sessions"

        for date_dir in sessions_path.iterdir():
            if date_dir.is_dir():
                try:
                    dir_date = datetime.strptime(date_dir.name, "%Y-%m-%d")
                    if dir_date < cutoff_date:
                        import shutil

                        shutil.rmtree(date_dir)
                        self.logger.info(f"Удалена старая сессия: {date_dir}")
                except ValueError:
                    # Неправильный формат даты в имени папки
                    continue

        # Очистка кеша
        cache_path = self.base_path / "cache"
        for cache_file in cache_path.glob("*.json"):
            if cache_file.stat().st_mtime < cutoff_date.timestamp():
                cache_file.unlink()
                self.logger.info(f"Удален старый кеш: {cache_file}")

    def get_stats(self) -> Dict[str, Any]:
        """
        Получить статистику использования хранилища

        Returns:
            Dict: Статистика хранилища
        """

        def get_dir_size(path: Path) -> int:
            """Получить размер директории"""
            total = 0
            for file in path.rglob("*"):
                if file.is_file():
                    total += file.stat().st_size
            return total

        def count_files(path: Path, pattern: str = "*") -> int:
            """Подсчитать файлы в директории"""
            return len(list(path.rglob(pattern)))

        stats = {
            "base_path": str(self.base_path),
            "total_size_mb": round(get_dir_size(self.base_path) / 1024 / 1024, 2),
            "sessions": {
                "count": count_files(
                    self.base_path / "parsing_results" / "sessions", "*.json"
                ),
                "size_mb": round(
                    get_dir_size(self.base_path / "parsing_results" / "sessions")
                    / 1024
                    / 1024,
                    2,
                ),
            },
            "reports": {
                "count": count_files(
                    self.base_path / "parsing_results" / "reports", "*.json"
                ),
                "size_mb": round(
                    get_dir_size(self.base_path / "parsing_results" / "reports")
                    / 1024
                    / 1024,
                    2,
                ),
            },
            "exports": {
                "count": count_files(self.base_path / "parsing_results" / "exports"),
                "size_mb": round(
                    get_dir_size(self.base_path / "parsing_results" / "exports")
                    / 1024
                    / 1024,
                    2,
                ),
            },
            "cache": {
                "count": count_files(self.base_path / "cache", "*.json"),
                "size_mb": round(
                    get_dir_size(self.base_path / "cache") / 1024 / 1024, 2
                ),
            },
            "logs": {
                "count": count_files(self.base_path / "logs", "*.log"),
                "size_mb": round(
                    get_dir_size(self.base_path / "logs") / 1024 / 1024, 2
                ),
            },
        }

        return stats


# Глобальный экземпляр менеджера данных
data_manager = DataManager()
