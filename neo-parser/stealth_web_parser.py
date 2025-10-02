"""
NEO Stealth Web Parser - Максимально незаметный парсер
Обходит все основные защиты: Cloudflare, reCAPTCHA, bot detection
"""

import undetected_chromedriver as uc
from selenium_stealth import stealth
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, WebDriverException
from fake_useragent import UserAgent
import cloudscraper
import requests_html
import random
import time
import json
from typing import Dict, Any, List, Optional
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse
import logging
from base_parser import WebParserBase

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class StealthWebParser(WebParserBase):
    """Супер-стелс парсер для обхода всех защит"""

    def __init__(
        self,
        headless: bool = False,
        use_proxy: bool = False,
        proxy_list: List[str] = None,
    ):
        """Инициализация стелс-парсера"""
        super().__init__()
        self.headless = headless
        self.use_proxy = use_proxy
        self.proxy_list = proxy_list or []
        self.ua = UserAgent()
        self.driver = None
        self.session = None
        self.scraper = None

        # Настройки для человекоподобного поведения
        self.human_delays = {
            "min_delay": 1.5,
            "max_delay": 4.0,
            "typing_delay": 0.1,
            "scroll_delay": 0.5,
        }

        # Список реальных User-Agent'ов
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15",
        ]

        self._init_parsers()

    def _init_parsers(self):
        """Инициализация всех парсеров"""
        try:
            # CloudScraper для обхода Cloudflare
            self.scraper = cloudscraper.create_scraper(
                browser={"browser": "chrome", "platform": "windows", "desktop": True}
            )

            # Requests-HTML сессия
            self.session = requests_html.HTMLSession()
            self.session.headers.update(
                {
                    "User-Agent": random.choice(self.user_agents),
                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
                    "Accept-Language": "en-US,en;q=0.5",
                    "Accept-Encoding": "gzip, deflate",
                    "Connection": "keep-alive",
                    "Upgrade-Insecure-Requests": "1",
                }
            )

        except Exception as e:
            logger.error(f"Ошибка инициализации парсеров: {e}")

    def _create_stealth_driver(self) -> uc.Chrome:
        """Создание максимально стелс Chrome драйвера"""
        try:
            # Настройки Chrome для максимальной скрытности
            options = uc.ChromeOptions()

            if self.headless:
                options.add_argument("--headless=new")

            # Основные настройки для обхода детектирования
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option("useAutomationExtension", False)

            # Отключение логов и уведомлений
            options.add_argument("--disable-logging")
            options.add_argument("--disable-extensions")
            options.add_argument("--disable-plugins")
            options.add_argument("--disable-images")  # Ускорение загрузки
            options.add_argument(
                "--disable-javascript"
            )  # Можно включить при необходимости

            # Настройки окна
            options.add_argument("--window-size=1920,1080")
            options.add_argument("--start-maximized")

            # Прокси если нужно
            if self.use_proxy and self.proxy_list:
                proxy = random.choice(self.proxy_list)
                options.add_argument(f"--proxy-server={proxy}")

            # Случайный User-Agent
            user_agent = random.choice(self.user_agents)
            options.add_argument(f"--user-agent={user_agent}")

            # Создание драйвера
            driver = uc.Chrome(options=options, version_main=None)

            # Применение selenium-stealth
            stealth(
                driver,
                languages=["en-US", "en"],
                vendor="Google Inc.",
                platform="Win32",
                webgl_vendor="Intel Inc.",
                renderer="Intel Iris OpenGL Engine",
                fix_hairline=True,
            )

            # Дополнительные скрипты для маскировки
            driver.execute_script(
                "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
            )
            driver.execute_script(
                "Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})"
            )
            driver.execute_script(
                "Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})"
            )

            return driver

        except Exception as e:
            logger.error(f"Ошибка создания драйвера: {e}")
            return None

    def _human_delay(self, min_delay: float = None, max_delay: float = None):
        """Человекоподобные задержки"""
        min_d = min_delay or self.human_delays["min_delay"]
        max_d = max_delay or self.human_delays["max_delay"]
        delay = random.uniform(min_d, max_d)
        time.sleep(delay)

    def _human_scroll(self, driver):
        """Человекоподобная прокрутка страницы"""
        try:
            # Получаем высоту страницы
            total_height = driver.execute_script("return document.body.scrollHeight")
            viewport_height = driver.execute_script("return window.innerHeight")

            # Прокручиваем постепенно
            current_position = 0
            while current_position < total_height:
                # Случайный размер прокрутки
                scroll_step = random.randint(100, 300)
                current_position += scroll_step

                driver.execute_script(f"window.scrollTo(0, {current_position});")
                time.sleep(random.uniform(0.1, 0.5))

                # Иногда прокручиваем назад (как человек)
                if random.random() < 0.1:
                    back_scroll = random.randint(50, 150)
                    current_position -= back_scroll
                    driver.execute_script(f"window.scrollTo(0, {current_position});")
                    time.sleep(random.uniform(0.1, 0.3))

            # Возвращаемся наверх
            driver.execute_script("window.scrollTo(0, 0);")

        except Exception as e:
            logger.error(f"Ошибка прокрутки: {e}")

    def _random_mouse_movement(self, driver):
        """Случайные движения мыши"""
        try:
            actions = ActionChains(driver)

            # Несколько случайных движений
            for _ in range(random.randint(2, 5)):
                x = random.randint(100, 800)
                y = random.randint(100, 600)
                actions.move_by_offset(x, y)
                time.sleep(random.uniform(0.1, 0.3))

            actions.perform()

        except Exception as e:
            logger.error(f"Ошибка движения мыши: {e}")

    def _bypass_cloudflare(self, url: str) -> Optional[str]:
        """Обход Cloudflare защиты"""
        try:
            logger.info("Попытка обхода Cloudflare...")
            response = self.scraper.get(url, timeout=30)

            if response.status_code == 200:
                logger.info("Cloudflare успешно обойден!")
                return response.text
            else:
                logger.warning(f"Cloudflare не обойден, статус: {response.status_code}")
                return None

        except Exception as e:
            logger.error(f"Ошибка обхода Cloudflare: {e}")
            return None

    def parse_with_multiple_methods(
        self, url: str, parse_level: str = "medium"
    ) -> Dict[str, Any]:
        """Парсинг с использованием нескольких методов"""
        results = {
            "url": url,
            "methods_tried": [],
            "successful_method": None,
            "data": None,
            "metadata": {
                "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "parse_level": parse_level,
            },
        }

        # Метод 1: CloudScraper (быстрый, обходит Cloudflare)
        try:
            logger.info("Попытка парсинга через CloudScraper...")
            html_content = self._bypass_cloudflare(url)

            if html_content:
                results["methods_tried"].append("cloudscraper")
                results["successful_method"] = "cloudscraper"
                results["data"] = self._parse_html_content(
                    html_content, url, parse_level
                )
                return results

        except Exception as e:
            logger.error(f"CloudScraper не сработал: {e}")

        # Метод 2: Requests-HTML (средний, поддерживает JS)
        try:
            logger.info("Попытка парсинга через Requests-HTML...")
            r = self.session.get(url, timeout=30)
            r.html.render(timeout=20)  # Рендерим JS

            results["methods_tried"].append("requests_html")
            results["successful_method"] = "requests_html"
            results["data"] = self._parse_html_content(r.html.html, url, parse_level)
            return results

        except Exception as e:
            logger.error(f"Requests-HTML не сработал: {e}")

        # Метод 3: Undetected Chrome (самый мощный, но медленный)
        try:
            logger.info("Попытка парсинга через Undetected Chrome...")
            return self._parse_with_selenium(url, parse_level, results)

        except Exception as e:
            logger.error(f"Selenium не сработал: {e}")

        # Если все методы не сработали
        results["error"] = "Все методы парсинга не сработали"
        results["status"] = "failed"
        return results

    def _parse_with_selenium(
        self, url: str, parse_level: str, results: Dict
    ) -> Dict[str, Any]:
        """Парсинг с помощью Selenium"""
        driver = None
        try:
            driver = self._create_stealth_driver()
            if not driver:
                raise Exception("Не удалось создать драйвер")

            logger.info(f"Загружаем страницу: {url}")
            driver.get(url)

            # Человекоподобное поведение
            self._human_delay(2, 4)
            self._random_mouse_movement(driver)
            self._human_delay(1, 2)

            # Ждем загрузки страницы
            WebDriverWait(driver, 20).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )

            # Прокручиваем страницу как человек
            if parse_level in ["medium", "deep"]:
                self._human_scroll(driver)
                self._human_delay(1, 3)

            # Получаем HTML
            html_content = driver.page_source

            results["methods_tried"].append("selenium")
            results["successful_method"] = "selenium"
            results["data"] = self._parse_html_content(html_content, url, parse_level)

            return results

        except Exception as e:
            logger.error(f"Ошибка Selenium парсинга: {e}")
            results["error"] = str(e)
            return results

        finally:
            if driver:
                try:
                    driver.quit()
                except:
                    pass

    # Используем метод _parse_html_content из базового класса

    # Все методы извлечения данных наследуются от WebParserBase

    def __del__(self):
        """Очистка ресурсов"""
        try:
            if self.session:
                self.session.close()
        except:
            pass
