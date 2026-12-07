"""Этап 2. Запрос к API Википедии."""

from urllib.parse import quote_plus

import requests


class WikipediaApiError(Exception):
    """Исключение, возникающее при ошибках обращения к API Википедии."""


class WikipediaApiClient:
    """Клиент для выполнения HTTP-запросов к MediaWiki API."""

    BASE_URL = "https://ru.wikipedia.org/w/api.php"
    TIMEOUT_SECONDS = 10
    USER_AGENT = "OOPSearchConsoleApp/1.0 (educational project)"

    def fetch_raw(self, query: str) -> dict:
        """Выполняет поисковый запрос и возвращает сырой JSON-ответ (dict).

        :param query: Поисковый запрос пользователя.
        :raises WikipediaApiError: При сетевой ошибке или невалидном JSON.
        """
        # Выполняем percent-encoding (URL Encoding) для запроса
        encoded_query = quote_plus(query)

        url = (
            f"{self.BASE_URL}?action=query&list=search&utf8=&format=json"
            f"&srsearch={encoded_query}"
        )

        try:
            response = requests.get(
                url,
                headers={"User-Agent": self.USER_AGENT},
                timeout=self.TIMEOUT_SECONDS,
            )
            # Проверяем, что сервер ответил кодом 200 (OK)
            response.raise_for_status()

            # Возвращаем ответ в виде словаря Python
            return response.json()

        except requests.RequestException as exc:
            raise WikipediaApiError(
                f"Не удалось выполнить запрос к Википедии: {exc}"
            ) from exc
        except ValueError as exc:
            raise WikipediaApiError(
                "Сервер вернул некорректный JSON."
            ) from exc