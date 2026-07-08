import hashlib
import requests


def check_password(password):

    sha1 = hashlib.sha1(

        password.encode()

    ).hexdigest().upper()

    prefix = sha1[:5]

    suffix = sha1[5:]

    url = (

        f"https://api.pwnedpasswords.com/range/{prefix}"

    )

    response = requests.get(url)

    hashes = response.text.splitlines()

    for h in hashes:

        parts = h.split(":")

        if parts[0] == suffix:

            return int(parts[1])

    return 0