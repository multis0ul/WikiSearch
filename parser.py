"""Этап 3. Разбор сырого ответа API в список моделей."""

import html
import re
from typing import Iterable

from models import SearchResult

_TAG_RE = re.compile(r"<[^>]+>")


class ResponseParserError(Exception):
    """Некорректная структура ответа API."""


class SearchResponseParser:
    """Преобразует сырой JSON от Википедии в список SearchResult."""

    def parse(self, payload: dict) -> list[SearchResult]:
        try:
            raw_items: Iterable[dict] = payload["query"]["search"]
        except (KeyError, TypeError) as exc:
            raise ResponseParserError(
                "Неожиданная структура ответа от API."
            ) from exc

        results: list[SearchResult] = []
        for item in raw_items:
            try:
                page_id = int(item["pageid"])
                title = html.unescape(str(item["title"]))
                snippet = self._strip_tags(str(item.get("snippet", "")))
            except (KeyError, TypeError, ValueError):
                continue
            results.append(
                SearchResult(page_id=page_id, title=title, snippet=snippet)
            )
        return results

    @staticmethod
    def _strip_tags(text: str) -> str:
        return html.unescape(_TAG_RE.sub("", text)).strip()