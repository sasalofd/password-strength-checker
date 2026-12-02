from pathlib import Path

MIN_LENGTH = 8
MAX_LENGTH = 128
MAX_REPEATS = 3
COMMON_PASSWORDS_FILE = Path(__file__).resolve().parent / "common_passwords.txt"


def load_common_passwords(filepath: Path = COMMON_PASSWORDS_FILE) -> set[str]:
    """Зчитує перелік найпоширеніших паролів із текстового файлу."""
    if not filepath.exists():
        return set()
    with filepath.open("r", encoding="utf-8") as f:
        return {line.strip().lower() for line in f if line.strip()}


def validate_input(password: str) -> str | None:
    """Перевіряє коректність введеного рядка і повертає опис помилки або None."""
    if not password:
        return "Помилка: введено порожній рядок. Введіть пароль для перевірки."
    if any(ch.isspace() for ch in password):
        return "Помилка: пароль не повинен містити пробілів або символів табуляції."
    if any(not ch.isprintable() for ch in password):
        return "Помилка: ввід містить недопустимі керуючі символи."
    if len(password) > MAX_LENGTH:
        return (
            f"Помилка: довжина пароля перевищує максимально допустимі "
            f"{MAX_LENGTH} символів."
        )
    return None


def has_consecutive_repeats(password: str, limit: int = MAX_REPEATS) -> bool:
    """Перевіряє, чи містить пароль задану кількість однакових символів поспіль."""
    if limit <= 1:
        return bool(password)
    streak = 1
    for i in range(1, len(password)):
        if password[i] == password[i - 1]:
            streak += 1
            if streak >= limit:
                return True
        else:
            streak = 1
    return False


def evaluate_password(password: str) -> str:
    """Оцінює пароль за набором правил і повертає статус із поясненням."""
    error = validate_input(password)
    if error is not None:
        return error

    issues: list[str] = []

    if len(password) < MIN_LENGTH:
        issues.append(f"довжина менше {MIN_LENGTH} символів")
    if not any(ch.islower() for ch in password):
        issues.append("немає малих літер")
    if not any(ch.isupper() for ch in password):
        issues.append("немає великих літер")
    if not any(ch.isdigit() for ch in password):
        issues.append("немає цифр")
    if not any(not ch.isalnum() and not ch.isspace() for ch in password):
        issues.append("немає спеціальних символів")
    if has_consecutive_repeats(password):
        issues.append(f"є {MAX_REPEATS} однакові символи поспіль")
    if password.lower() in load_common_passwords():
        issues.append("пароль є серед найпоширеніших")

    if not issues:
        return "надійний"
    return "слабкий: " + ", ".join(issues)
