import sys
from pathlib import Path
from string_utils import is_control, is_punctuation, is_symbol

MIN_LENGTH = 8
MAX_LENGTH = 128
MAX_REPEATS = 3
BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
COMMON_PASSWORDS_FILE = BASE_DIR / "common_passwords.txt"

SCORE_LENGTH = 20
SCORE_LOWER = 10
SCORE_UPPER = 10
SCORE_DIGIT = 15
SCORE_SPECIAL = 15
SCORE_NO_REPEATS = 15
SCORE_NOT_COMMON = 15


def classify_char(ch):
    # классификация символа юникода через подключенный модуль string_utils
    if is_control(ch):
        return "керуючий"
    if ch.isalpha():
        return "літера"
    if ch.isascii() and ch.isdigit():
        return "цифра"
    if is_punctuation(ch) or is_symbol(ch):
        return "розділовий знак"
    return "інше"


def find_sequences(text):
    if len(text) < 3:
        return []
    patterns = [
        "0123456789",
        "abcdefghijklmnopqrstuvwxyz",
        "qwertyuiop",
        "asdfghjkl",
        "zxcvbnm",
    ]
    res = []
    low = text.lower()
    for i in range(len(low) - 2):
        chunk = low[i:i + 3]
        for p in patterns:
            if chunk in p or chunk[::-1] in p:
                res.append(text[i:i + 3])
                break
    return res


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
    if any(classify_char(ch) == "керуючий" or not ch.isprintable() for ch in password):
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
    """Оцінює пароль за всіма правилами включно зі словником і повертає бал 0–100."""
    error = validate_input(password)
    if error is not None:
        return error

    kinds = [classify_char(ch) for ch in password]

    score = 0
    gained: list[str] = []
    missing: list[str] = []

    if len(password) >= MIN_LENGTH:
        score += SCORE_LENGTH
        gained.append(f"довжина +{SCORE_LENGTH}")
    else:
        missing.append(f"довжина від {MIN_LENGTH}")

    if any(ch.islower() and k == "літера" for ch, k in zip(password, kinds)):
        score += SCORE_LOWER
        gained.append(f"малі літери +{SCORE_LOWER}")
    else:
        missing.append("малі літери")

    if any(ch.isupper() and k == "літера" for ch, k in zip(password, kinds)):
        score += SCORE_UPPER
        gained.append(f"великі літери +{SCORE_UPPER}")
    else:
        missing.append("великі літери")

    if "цифра" in kinds:
        score += SCORE_DIGIT
        gained.append(f"цифри +{SCORE_DIGIT}")
    else:
        missing.append("цифри")

    if any(k in ("розділовий знак", "інше") for k in kinds):
        score += SCORE_SPECIAL
        gained.append(f"спецсимволи +{SCORE_SPECIAL}")
    else:
        missing.append("спецсимволи")

    if not has_consecutive_repeats(password):
        score += SCORE_NO_REPEATS
        gained.append(f"без повторів +{SCORE_NO_REPEATS}")
    else:
        missing.append("відсутність повторів")

    if password.lower() not in load_common_passwords():
        score += SCORE_NOT_COMMON
        gained.append(f"не серед найпоширеніших +{SCORE_NOT_COMMON}")
    else:
        missing.append("відсутність у списку найпоширеніших")

    seqs = find_sequences(password)
    seq_note = f"; знайдено послідовності: {', '.join(seqs)}" if seqs else ""

    gained_text = ", ".join(gained) if gained else "немає"
    if not missing:
        return f"оцінка {score}/100 (нараховано: {gained_text}){seq_note}"
    return f"оцінка {score}/100 (нараховано: {gained_text}; не вистачає: {', '.join(missing)}){seq_note}"
