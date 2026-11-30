"""Модуль для оцінювання надійності пароля."""

MIN_LENGTH = 8


def evaluate_password(password: str) -> str:
    """Оцінює пароль за набором правил і повертає статус із поясненням."""
    issues: list[str] = []

    if len(password) < MIN_LENGTH:
        issues.append(f"довжина менше {MIN_LENGTH} символів")
    if not any(ch.islower() for ch in password):
        issues.append("немає малих літер")
    if not any(ch.isupper() for ch in password):
        issues.append("немає великих літер")

    if not issues:
        return "надійний"
    return "слабкий: " + ", ".join(issues)
