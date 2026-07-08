common_passwords = [

    "password",

    "123456",

    "admin",

    "welcome",

    "password123",

    "qwerty",

    "letmein",

    "abc123",

    "admin123",

    "12345678"

]


def breached(password):

    return password.lower() in common_passwords