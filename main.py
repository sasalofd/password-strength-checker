"""Точка входу консольного застосунку перевірки надійності пароля."""

from checker import evaluate_password


def main() -> None:
    """Зчитує пароль із консолі та виводить результат його оцінювання."""
    password = input("Введіть пароль для перевірки: ")
    result = evaluate_password(password)
    print(result)


if __name__ == "__main__":
    main()
