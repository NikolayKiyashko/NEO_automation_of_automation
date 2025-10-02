"""
Утилиты для работы с консолью и кодировкой
"""

import sys
import os


def safe_print(*args, **kwargs):
    """
    Безопасный вывод в консоль с обработкой кодировки
    """
    try:
        print(*args, **kwargs)
    except UnicodeEncodeError:
        # Конвертируем в ASCII с заменой проблемных символов
        safe_args = []
        for arg in args:
            if isinstance(arg, str):
                # Заменяем проблемные символы на ASCII аналоги
                safe_arg = arg.encode("ascii", errors="replace").decode("ascii")
                safe_args.append(safe_arg)
            else:
                safe_args.append(arg)
        print(*safe_args, **kwargs)


def setup_console_encoding():
    """
    Настройка кодировки консоли для Windows
    """
    if sys.platform.startswith("win"):
        try:
            # Попытка установить UTF-8 кодировку
            os.system("chcp 65001 >nul 2>&1")

            # Альтернативный способ для Python 3.7+
            if hasattr(sys.stdout, "reconfigure"):
                sys.stdout.reconfigure(encoding="utf-8", errors="replace")
                sys.stderr.reconfigure(encoding="utf-8", errors="replace")

        except Exception:
            # Если не получается, используем безопасный вывод
            pass


def print_header(title: str, width: int = 50):
    """Вывод заголовка"""
    safe_print("=" * width)
    safe_print(title.center(width))
    safe_print("=" * width)


def print_status(status: str, message: str):
    """Вывод статуса с сообщением"""
    status_map = {
        "info": "[INFO]",
        "success": "[SUCCESS]",
        "error": "[ERROR]",
        "warning": "[WARNING]",
        "test": "[TEST]",
        "parse": "[PARSE]",
        "save": "[SAVE]",
        "stats": "[STATS]",
    }

    prefix = status_map.get(status.lower(), f"[{status.upper()}]")
    safe_print(f"{prefix} {message}")


def print_test_result(test_name: str, success: bool, details: str = ""):
    """Вывод результата теста"""
    status = "[OK]" if success else "[FAIL]"
    message = f"{status} {test_name}"
    if details:
        message += f" - {details}"
    safe_print(message)


def print_progress(current: int, total: int, message: str = ""):
    """Вывод прогресса"""
    percentage = (current / total) * 100 if total > 0 else 0
    progress_msg = f"[PROGRESS] {current}/{total} ({percentage:.1f}%)"
    if message:
        progress_msg += f" - {message}"
    safe_print(progress_msg)


# Инициализация при импорте
setup_console_encoding()
