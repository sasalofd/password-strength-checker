
MIN_LENGTH = 8
MAX_LENGTH = 128
MAX_REPEATS = 3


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

    score = 0
    gained: list[str] = []
    missing: list[str] = []

    if len(password) >= MIN_LENGTH:
        score += 25
        gained.append("довжина +25")
    else:
        missing.append(f"довжина від {MIN_LENGTH}")

    if any(ch.islower() for ch in password):
        score += 10
        gained.append("малі літери +10")
    else:
        missing.append("малі літери")

    if any(ch.isupper() for ch in password):
        score += 10
        gained.append("великі літери +10")
    else:
        missing.append("великі літери")

    if any(ch.isdigit() for ch in password):
        score += 15
        gained.append("цифри +15")
    else:
        missing.append("цифри")

    if any(not ch.isalnum() and not ch.isspace() for ch in password):
        score += 20
        gained.append("спецсимволи +20")
    else:
        missing.append("спецсимволи")

    if not has_consecutive_repeats(password):
        score += 20
        gained.append("без повторів +20")
    else:
        missing.append("відсутність повторів")

    if not missing:
        return f"оцінка {score}/100 ({', '.join(gained)})"
    gained_text = ", ".join(gained) if gained else "немає"
    return f"оцінка {score}/100 (нараховано: {gained_text}; не вистачає: {', '.join(missing)})"
