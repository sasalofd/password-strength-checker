"""Точка входу консольного застосунку перевірки надійності пароля."""

from checker import evaluate_password


def main() -> None:
    """Запускає базову перевірку роботи модуля."""
    _ = evaluate_password("")


if __name__ == "__main__":
    main()
