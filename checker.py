"""Модуль для оцінювання надійності пароля."""

MIN_LENGTH = 8


def evaluate_password(password: str) -> str:
    """Оцінює пароль за набором правил і повертає статус із поясненням."""
    issues: list[str] = []

    if len(password) < MIN_LENGTH:
        issues.append(f"довжина менше {MIN_LENGTH} символів")

    if not issues:
        return "надійний"
    return "слабкий: " + ", ".join(issues)
