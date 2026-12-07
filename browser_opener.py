"""Этап 5. Открытие статьи в браузере."""

import webbrowser


class BrowserOpenerError(Exception):
    """Не удалось открыть страницу в браузере."""


class BrowserOpener:
    """Открывает URL статьи в браузере по умолчанию."""

    def open(self, url: str) -> None:
        try:
            opened = webbrowser.open(url, new=2)
        except Exception as exc:  # webbrowser может бросить разное
            raise BrowserOpenerError(
                f"Не удалось открыть браузер: {exc}"
            ) from exc
        if not opened:
            raise BrowserOpenerError(
                "Браузер не сообщил об успешном открытии страницы."
            )