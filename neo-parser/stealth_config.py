"""
Configuration для стелс-парсера
"""

import random
from typing import List, Dict, Any


class StealthConfig:
    """Configuration для максимально незаметного parsingа"""

    # Список реальных User-Agent'ов (обновляется регулярно)
    USER_AGENTS = [
        # Chrome Windows
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36",
        # Chrome macOS
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        # Firefox
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:121.0) Gecko/20100101 Firefox/121.0",
        # Safari
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
        # Edge
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0",
    ]

    # Бесплатные прокси (можно добавить свои)
    FREE_PROXIES = [
        # Добавьте сюда рабочие прокси в формате "ip:port"
        # Пример: "123.456.789.0:8080"
    ]

    # Премиум прокси (если есть)
    PREMIUM_PROXIES = [
        # Добавьте сюда премиум прокси с авторизацией
        # Формат: {"proxy": "ip:port", "auth": {"username": "user", "password": "pass"}}
    ]

    # Настройки для человекоподобного поведения
    HUMAN_BEHAVIOR = {
        "min_delay": 1.5,
        "max_delay": 4.0,
        "typing_delay_min": 0.05,
        "typing_delay_max": 0.15,
        "scroll_delay_min": 0.3,
        "scroll_delay_max": 0.8,
        "mouse_move_delay_min": 0.1,
        "mouse_move_delay_max": 0.5,
        "page_load_wait_min": 2.0,
        "page_load_wait_max": 5.0,
    }

    # Настройки Chrome для максимальной скрытности
    CHROME_OPTIONS = [
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--disable-blink-features=AutomationControlled",
        "--disable-extensions",
        "--disable-plugins",
        "--disable-images",  # Ускорение
        "--disable-logging",
        "--disable-gpu-logging",
        "--disable-software-rasterizer",
        "--disable-background-timer-throttling",
        "--disable-backgrounding-occluded-windows",
        "--disable-renderer-backgrounding",
        "--disable-features=TranslateUI",
        "--disable-ipc-flooding-protection",
        "--window-size=1920,1080",
        "--start-maximized",
    ]

    # Экспериментальные опции Chrome
    CHROME_EXPERIMENTAL_OPTIONS = {
        "excludeSwitches": ["enable-automation"],
        "useAutomationExtension": False,
        "prefs": {
            "profile.default_content_setting_values.notifications": 2,
            "profile.default_content_settings.popups": 0,
            "profile.managed_default_content_settings.images": 2,  # Блокировка изображений
        },
    }

    # Заголовки для requests
    REQUEST_HEADERS = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9,ru;q=0.8",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Cache-Control": "max-age=0",
    }

    # Настройки для обхода различных защит
    BYPASS_SETTINGS = {
        "cloudflare": {
            "delay_min": 5,
            "delay_max": 10,
            "max_retries": 3,
        },
        "recaptcha": {
            "wait_timeout": 30,
            "solve_timeout": 120,
        },
        "rate_limiting": {
            "requests_per_minute": 10,
            "burst_delay": 60,
        },
    }

    @classmethod
    def get_random_user_agent(cls) -> str:
        """Получить случайный User-Agent"""
        return random.choice(cls.USER_AGENTS)

    @classmethod
    def get_random_proxy(cls, premium: bool = False) -> str:
        """Получить случайный прокси"""
        if premium and cls.PREMIUM_PROXIES:
            return random.choice(cls.PREMIUM_PROXIES)
        elif cls.FREE_PROXIES:
            return random.choice(cls.FREE_PROXIES)
        return None

    @classmethod
    def get_random_headers(cls) -> Dict[str, str]:
        """Получить случайные заголовки"""
        headers = cls.REQUEST_HEADERS.copy()
        headers["User-Agent"] = cls.get_random_user_agent()
        return headers

    @classmethod
    def get_human_delay(cls, delay_type: str = "default") -> float:
        """Получить человекоподобную задержку"""
        behavior = cls.HUMAN_BEHAVIOR

        if delay_type == "typing":
            return random.uniform(
                behavior["typing_delay_min"], behavior["typing_delay_max"]
            )
        elif delay_type == "scroll":
            return random.uniform(
                behavior["scroll_delay_min"], behavior["scroll_delay_max"]
            )
        elif delay_type == "mouse":
            return random.uniform(
                behavior["mouse_move_delay_min"], behavior["mouse_move_delay_max"]
            )
        elif delay_type == "page_load":
            return random.uniform(
                behavior["page_load_wait_min"], behavior["page_load_wait_max"]
            )
        else:
            return random.uniform(behavior["min_delay"], behavior["max_delay"])


# Список популярных сайтов для тестирования
TEST_SITES = [
    "https://httpbin.org/headers",  # Показывает заголовки
    "https://www.whatismybrowser.com/",  # Детектор браузера
    "https://bot.sannysoft.com/",  # Детектор ботов
    "https://intoli.com/blog/not-possible-to-block-chrome-headless/chrome-headless-test.html",  # Тест headless
    "https://arh.antoinevastel.com/bots/areyouheadless",  # Еще один тест
]

# Список сайтов с защитой Cloudflare для тестирования
CLOUDFLARE_TEST_SITES = [
    "https://nowsecure.nl/",
    "https://ipleak.net/",
]
