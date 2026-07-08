from zxcvbn import zxcvbn


def analyze_password(password):

    return zxcvbn(password)