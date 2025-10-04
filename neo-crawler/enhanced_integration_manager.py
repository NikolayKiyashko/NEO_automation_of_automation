#!/usr/bin/env python3
"""
NEO Framework - Enhanced Crawler Integration Manager
Улучшенная integration краулера и парсера для максимального сбора данных
"""

import requests
import asyncio
import json
from typing import Dict, List, Any, Optional
from datetime import datetime
import time


class EnhancedCrawlerIntegrationManager:
    """Улучшенный менеджер интеграции для максимального сбора данных"""

    def __init__(
        self,
        crawler_url: str = "http://localhost:8005",
        parser_url: str = "http://localhost:8001",
    ):
        self.crawler_url = crawler_url
        self.parser_url = parser_url
        self.integration_results = []

    async def full_website_analysis(
        self,
        start_url: str,
        max_pages: int = 20,
        stealth_mode: bool = True,
        analysis_depth: str = "deep",
    ) -> Dict[str, Any]:
        """
        Полный analysis сайта с максимальным сбором данных

        Args:
            start_url: URL для начала analysisа
            max_pages: Максимальное количество страниц
            stealth_mode: Использовать скрытый режим
            analysis_depth: Глубина analysisа (basic, standard, deep)
        """
        print(f"[INTEGRATION] Начинаем полный analysis сайта: {start_url}")
        print(
            f"[INTEGRATION] Параметры: {max_pages} страниц, stealth={stealth_mode}, depth={analysis_depth}"
        )

        start_time = time.time()

        # Этап 1: Краулинг сайта
        print("\n[STEP 1] Краулинг сайта...")
        crawl_results = await self._crawl_website_enhanced(
            start_url, max_pages, stealth_mode
        )
        if not crawl_results:
            return {"error": "Краулинг не удался"}

        print(
            f"[OK] [STEP 1] Краулинг completed: {crawl_results['total_pages']} страниц"
        )

        # Этап 2: Детальный parsing каждой страницы
        print("\n[STEP 2] Детальный parsing страниц...")
        parsed_pages = await self._parse_all_pages_enhanced(
            crawl_results["pages"], analysis_depth
        )

        print(f"[OK] [STEP 2] Parsing completed: {len(parsed_pages)} страниц обработано")

        # Этап 3: Analysis и агрегация данных
        print("\n[STEP 3] Analysis и агрегация данных...")
        analysis_results = await self._analyze_and_aggregate_data(
            parsed_pages, analysis_depth
        )

        print(f"[OK] [STEP 3] Analysis completed")

        # Этап 4: Generation пользовательских сценариев
        print("\n[STEP 4] Generation пользовательских сценариев...")
        user_scenarios = await self._generate_user_scenarios(
            parsed_pages, analysis_results
        )

        print(f"[OK] [STEP 4] Сценарии сгенерированы: {len(user_scenarios)} сценариев")

        # Итоговые результаты
        total_time = time.time() - start_time

        results = {
            "integration_status": "completed",
            "analysis_summary": {
                "start_url": start_url,
                "total_pages_crawled": crawl_results["total_pages"],
                "total_pages_parsed": len(parsed_pages),
                "total_forms_found": analysis_results["total_forms"],
                "total_elements_found": analysis_results["total_elements"],
                "total_links_found": analysis_results["total_links"],
                "user_scenarios_generated": len(user_scenarios),
                "analysis_duration_seconds": total_time,
                "analysis_depth": analysis_depth,
            },
            "crawl_results": crawl_results,
            "parsed_pages": parsed_pages,
            "analysis_results": analysis_results,
            "user_scenarios": user_scenarios,
            "timestamp": datetime.now().isoformat(),
        }

        print(
            f"\n[SUCCESS] [INTEGRATION] Полный analysis completed за {total_time:.2f} секунд!"
        )
        print(f"[RESULTS] [INTEGRATION] Результаты: {results['analysis_summary']}")

        return results

    async def _crawl_website_enhanced(
        self, start_url: str, max_pages: int, stealth_mode: bool
    ) -> Optional[Dict[str, Any]]:
        """Улучшенный краулинг с дополнительными параметрами"""
        try:
            payload = {
                "start_url": start_url,
                "max_pages": max_pages,
                "stealth_mode": stealth_mode,
                "extract_forms": True,
                "extract_links": True,
                "extract_elements": True,
                "follow_external": False,  # Фокусируемся на внутренних страницах
                "delay_range": [1, 3],  # Более реалистичные задержки
            }

            response = requests.post(f"{self.crawler_url}/crawl-website", json=payload)
            if response.status_code == 200:
                data = response.json()
                crawl_id = data["crawl_id"]

                # Ждем completedия краулинга
                return await self._wait_for_crawl_completion(crawl_id)
            else:
                print(f"[ERROR] Error краулинга: {response.status_code}")
                return None

        except Exception as e:
            print(f"[ERROR] Error краулинга: {e}")
            return None

    async def _parse_all_pages_enhanced(
        self, pages: List[Dict], analysis_depth: str
    ) -> List[Dict[str, Any]]:
        """Детальный parsing всех страниц с разной глубиной analysisа"""
        parsed_pages = []

        for i, page in enumerate(pages, 1):
            print(f"  [PARSE] Parsing страницы {i}/{len(pages)}: {page['url']}")

            try:
                # Базовый parsing
                parsed_page = await self._parse_single_page_enhanced(
                    page, analysis_depth
                )
                if parsed_page:
                    parsed_pages.append(parsed_page)
                    print(
                        f"    [OK] Страница обработана: {len(parsed_page.get('forms', []))} форм, {len(parsed_page.get('elements', []))} элементов"
                    )
                else:
                    print(f"    [SKIP] Страница пропущена")

            except Exception as e:
                print(f"    [ERROR] Error parsingа: {e}")
                continue

        return parsed_pages

    async def _parse_single_page_enhanced(
        self, page: Dict, analysis_depth: str
    ) -> Optional[Dict[str, Any]]:
        """Улучшенный parsing одной страницы"""
        try:
            # Проверяем доступность парсера
            health_response = requests.get(f"{self.parser_url}/health", timeout=5)
            if health_response.status_code != 200:
                print(f"    [WARNING] Парсер недоступен, используем базовые данные")
                return page

            # Параметры parsingа в зависимости от глубины
            parse_params = self._get_parse_parameters(analysis_depth)

            payload = {
                "url": page["url"],
                "html_content": page.get("html_content", ""),
                **parse_params,
            }

            response = requests.post(f"{self.parser_url}/parse", json=payload)
            if response.status_code == 200:
                parsed_data = response.json()
                # Объединяем данные краулера и парсера
                page.update(parsed_data)
                return page
            else:
                print(f"    [WARNING] Parsing не удался: {response.status_code}")
                return page

        except Exception as e:
            print(f"    [ERROR] Error parsingа: {e}")
            return page

    def _get_parse_parameters(self, analysis_depth: str) -> Dict[str, Any]:
        """Получить параметры parsingа в зависимости от глубины analysisа"""
        base_params = {
            "extract_forms": True,
            "extract_elements": True,
            "extract_links": True,
        }

        if analysis_depth == "deep":
            return {
                **base_params,
                "extract_metadata": True,
                "extract_scripts": True,
                "extract_styles": True,
                "extract_images": True,
                "analyze_structure": True,
                "detect_frameworks": True,
            }
        elif analysis_depth == "standard":
            return {**base_params, "extract_metadata": True, "analyze_structure": True}
        else:  # basic
            return base_params

    async def _analyze_and_aggregate_data(
        self, parsed_pages: List[Dict], analysis_depth: str
    ) -> Dict[str, Any]:
        """Analysis и агрегация собранных данных"""
        analysis = {
            "total_forms": 0,
            "total_elements": 0,
            "total_links": 0,
            "form_types": {},
            "element_types": {},
            "common_patterns": [],
            "site_structure": {},
            "user_interaction_points": [],
        }

        for page in parsed_pages:
            # Подсчет форм
            forms = page.get("forms", [])
            analysis["total_forms"] += len(forms)

            # Analysis типов форм
            for form in forms:
                form_type = form.get("method", "GET")
                analysis["form_types"][form_type] = (
                    analysis["form_types"].get(form_type, 0) + 1
                )

            # Подсчет элементов
            elements = page.get("elements", [])
            analysis["total_elements"] += len(elements)

            # Analysis типов элементов
            for element in elements:
                element_type = element.get("type", "unknown")
                analysis["element_types"][element_type] = (
                    analysis["element_types"].get(element_type, 0) + 1
                )

            # Подсчет ссылок
            links = page.get("links", [])
            analysis["total_links"] += len(links)

            # Точки взаимодействия пользователя
            if forms or elements:
                analysis["user_interaction_points"].append(
                    {
                        "url": page["url"],
                        "title": page.get("title", ""),
                        "forms_count": len(forms),
                        "elements_count": len(elements),
                        "interaction_score": len(forms) * 2 + len(elements),
                    }
                )

        # Сортируем точки взаимодействия по релевантности
        analysis["user_interaction_points"].sort(
            key=lambda x: x["interaction_score"], reverse=True
        )

        return analysis

    async def _generate_user_scenarios(
        self, parsed_pages: List[Dict], analysis_results: Dict
    ) -> List[Dict[str, Any]]:
        """Generation пользовательских сценариев на основе собранных данных"""
        scenarios = []

        # Сценарий 1: Навигация по сайту
        if analysis_results["total_links"] > 0:
            scenarios.append(
                {
                    "scenario_id": "navigation",
                    "title": "Навигация по сайту",
                    "description": "Пользователь исследует структуру сайта через ссылки",
                    "steps": [
                        "Открыть главную страницу",
                        "Изучить доступные ссылки",
                        "Перейти по интересующим разделам",
                        "Вернуться на главную страницу",
                    ],
                    "expected_elements": ["ссылки", "навигационное меню"],
                    "priority": "high",
                }
            )

        # Сценарий 2: Работа с формами
        if analysis_results["total_forms"] > 0:
            scenarios.append(
                {
                    "scenario_id": "form_interaction",
                    "title": "Взаимодействие с формами",
                    "description": "Пользователь заполняет и отправляет формы на сайте",
                    "steps": [
                        "Найти форму на странице",
                        "Заполнить обязательные поля",
                        "Проверить валидацию",
                        "Отправить форму",
                        "Проверить результат",
                    ],
                    "expected_elements": ["формы", "поля ввода", "кнопки отправки"],
                    "priority": "high",
                }
            )

        # Сценарий 3: Поиск и фильтрация
        search_elements = [
            elem
            for elem in analysis_results["element_types"]
            if "search" in elem.lower() or "filter" in elem.lower()
        ]
        if search_elements:
            scenarios.append(
                {
                    "scenario_id": "search_filter",
                    "title": "Поиск и фильтрация",
                    "description": "Пользователь использует поиск и фильтры на сайте",
                    "steps": [
                        "Найти поле поиска",
                        "Ввести поисковый запрос",
                        "Применить фильтры",
                        "Просмотреть результаты",
                        "Очистить фильтры",
                    ],
                    "expected_elements": search_elements,
                    "priority": "medium",
                }
            )

        # Сценарий 4: Адаптивность
        scenarios.append(
            {
                "scenario_id": "responsive_design",
                "title": "Адаптивный дизайн",
                "description": "Check работы сайта на разных устройствах",
                "steps": [
                    "Открыть сайт на десктопе",
                    "Изменить размер окна",
                    "Проверить мобильную версию",
                    "Тестировать на планшете",
                ],
                "expected_elements": ["адаптивные элементы", "мобильное меню"],
                "priority": "medium",
            }
        )

        return scenarios

    async def _wait_for_crawl_completion(
        self, crawl_id: str, timeout: int = 300
    ) -> Optional[Dict[str, Any]]:
        """Ожидание completedия краулинга"""
        start_time = datetime.now()

        while (datetime.now() - start_time).total_seconds() < timeout:
            try:
                status_response = requests.get(
                    f"{self.crawler_url}/crawl-status/{crawl_id}"
                )
                if status_response.status_code == 200:
                    status_data = status_response.json()
                    status = status_data["status"]

                    if status == "completed":
                        results_response = requests.get(
                            f"{self.crawler_url}/crawl-results/{crawl_id}"
                        )
                        if results_response.status_code == 200:
                            return results_response.json()
                    elif status == "failed":
                        print(
                            f"[ERROR] Краулинг не удался: {status_data.get('error', 'Unknown error')}"
                        )
                        return None

                    await asyncio.sleep(5)
                else:
                    print(
                        f"[ERROR] Error проверки статуса: {status_response.status_code}"
                    )
                    return None

            except Exception as e:
                print(f"[ERROR] Error ожидания: {e}")
                return None

        print("[TIMEOUT] Краулинг не завершился в установленное время")
        return None

    def get_integration_status(self) -> Dict[str, Any]:
        """Check статуса интеграции"""
        status = {
            "crawler": self._check_service_health(self.crawler_url),
            "parser": self._check_service_health(self.parser_url),
        }

        status["integration_ready"] = all(status.values())
        status["available_services"] = [
            name
            for name, health in status.items()
            if health and name != "integration_ready"
        ]

        return status

    def _check_service_health(self, service_url: str) -> bool:
        """Check здоровья serviceа"""
        try:
            response = requests.get(f"{service_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False
