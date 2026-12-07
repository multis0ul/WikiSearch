"""Этап 1. Считывание данных, введённых пользователем."""


class InputHandler:
    """Отвечает за корректный ввод запроса и выбора пользователя."""

    def read_query(self) -> str | None:
        """Считывает поисковый запрос. Возвращает None при пустом вводе/EOF."""
        try:
            query = input("Введите поисковый запрос: ").strip()
        except EOFError:
            return None
        return query or None

    def read_choice(self, max_index: int) -> int | None:
        """Считывает номер выбранной статьи (от 1 до max_index).

        Возвращает None, если пользователь отказался или ввёл некорректные данные.
        """
        try:
            raw = input(
                f"Выберите статью (1–{max_index}) или нажмите Enter для выхода: "
            ).strip()
        except EOFError:
            return None

        if not raw:
            return None

        try:
            choice = int(raw)
        except ValueError:
            print("Ошибка: нужно ввести число.")
            return None

        if not 1 <= choice <= max_index:
            print(f"Ошибка: число должно быть в диапазоне 1–{max_index}.")
            return None

        return choice