import hashlib
import requests


def check_password(password: str):
    """
    Check whether a password has appeared in known data breaches
    using the Have I Been Pwned k-Anonymity API.
    Returns:
        (found: bool, count: int)
    """

    sha1 = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()

    prefix = sha1[:5]
    suffix = sha1[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "PasswordAnalyzerPro"
            }
        )

        response.raise_for_status()

    except requests.RequestException:
        return None, 0

    for line in response.text.splitlines():

        hash_suffix, count = line.split(":")

        if hash_suffix == suffix:

            return True, int(count)

    return False, 0