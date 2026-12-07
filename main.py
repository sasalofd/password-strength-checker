"""Точка входу консольного застосунку перевірки надійності пароля."""

import ctypes
import sys

from checker import evaluate_password
from tests import run_tests


def configure_console_encoding() -> None:
    """Налаштовує кодування UTF-8 для введення і виведення в консолі Windows."""
    if sys.platform == "win32":
        try:
            ctypes.windll.kernel32.SetConsoleCP(65001)
            ctypes.windll.kernel32.SetConsoleOutputCP(65001)
        except OSError:
            pass
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except (OSError, ValueError):
                pass


def main() -> int:
    """Зчитує пароль із консолі та виводить результат його оцінювання."""
    configure_console_encoding()
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        return run_tests()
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
