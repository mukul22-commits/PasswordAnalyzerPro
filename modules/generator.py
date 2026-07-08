import secrets
import string


def generate_password(
    length=16,
    uppercase=True,
    lowercase=True,
    digits=True,
    symbols=True
):
    chars = ""

    if uppercase:
        chars += string.ascii_uppercase

    if lowercase:
        chars += string.ascii_lowercase

    if digits:
        chars += string.digits

    if symbols:
        chars += "!@#$%^&*()_+-=[]{}"

    if not chars:
        raise ValueError("Select at least one character type.")

    return "".join(
        secrets.choice(chars)
        for _ in range(length)
    )