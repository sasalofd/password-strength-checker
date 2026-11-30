"""Модуль для оцінювання надійності пароля."""

MIN_LENGTH = 8
MAX_REPEATS = 3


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

    if not issues:
        return "надійний"
    return "слабкий: " + ", ".join(issues)
