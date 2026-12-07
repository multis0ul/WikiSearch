"""Этап 4. Вывод результатов поиска в консоль."""

from typing import Sequence

from models import SearchResult


class ConsoleView:
    """Формирует человекочитаемый вывод в консоль."""

    def show_welcome(self) -> None:
        print("=== Поиск по Википедии ===")

    def show_message(self, message: str) -> None:
        print(message)

    def show_error(self, message: str) -> None:
        print(f"[Ошибка] {message}")

    def show_results(self, query: str, results: Sequence[SearchResult]) -> None:
        print(f'\nРезультаты поиска по запросу "{query}":')
        for index, result in enumerate(results, start=1):
            print(f"\n{index}. {result.title}")
            print(f"   {result.snippet}")
            print(f"   {result.article_url}")