"""Модели данных для результатов поиска."""

from dataclasses import dataclass


@dataclass(frozen=True)
class SearchResult:
    """Одна найденная статья Википедии."""

    page_id: int
    title: str
    snippet: str

    @property
    def article_url(self) -> str:
        """Ссылка на статью по её pageid."""
        return f"https://ru.wikipedia.org/w/index.php?curid={self.page_id}"