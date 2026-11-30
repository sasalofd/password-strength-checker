"""Точка входу консольного застосунку перевірки надійності пароля."""

import sys

from checker import evaluate_password


def main() -> int:
    """Зчитує пароль із консолі та виводить результат його оцінювання."""
    try:
        password = input("Введіть пароль для перевірки: ")
    except EOFError:
        print("Помилка: ввід не отримано (кінець потоку).")
        return 1
    except KeyboardInterrupt:
        print("\nРоботу перервано користувачем.")
        return 1

    result = evaluate_password(password)
    print(result)
    return 1 if result.startswith("Помилка:") else 0


if __name__ == "__main__":
    sys.exit(main())
