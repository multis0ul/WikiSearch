"""Точка входа: связывает этапы 1–5 в единый сценарий."""

import sys

from api_client import WikipediaApiClient, WikipediaApiError
from browser_opener import BrowserOpener, BrowserOpenerError
from console_view import ConsoleView
from input_handler import InputHandler
from parser import ResponseParserError, SearchResponseParser


def run() -> int:
    """Запускает один цикл поиска. Возвращает код выхода."""
    view = ConsoleView()
    input_handler = InputHandler()
    api_client = WikipediaApiClient()
    parser = SearchResponseParser()
    opener = BrowserOpener()

    view.show_welcome()

    # Этап 1: ввод
    query = input_handler.read_query()
    if query is None:
        view.show_error("Пустой запрос. Завершение работы.")
        return 1

    # Этап 2: запрос к API
    try:
        raw_payload = api_client.fetch_raw(query)
    except WikipediaApiError as exc:
        view.show_error(str(exc))
        return 1

    # Этап 3: разбор ответа
    try:
        results = parser.parse(raw_payload)
    except ResponseParserError as exc:
        view.show_error(str(exc))
        return 1

    if not results:
        view.show_message("По вашему запросу ничего не найдено.")
        return 0

    # Этап 4: вывод
    view.show_results(query, results)

    # Этап 5: выбор и открытие
    choice = input_handler.read_choice(len(results))
    if choice is None:
        view.show_message("Статья не выбрана. Выход.")
        return 0

    selected = results[choice - 1]
    try:
        opener.open(selected.article_url)
    except BrowserOpenerError as exc:
        view.show_error(str(exc))
        return 1

    view.show_message(f'Открываю статью "{selected.title}" в браузере.')
    return 0


if __name__ == "__main__":
    sys.exit(run())