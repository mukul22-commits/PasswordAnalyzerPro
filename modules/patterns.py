patterns = [

"qwerty",

"asdf",

"12345",

"password",

"admin",

"abcde"

]


def detect(password):

    password=password.lower()

    found=[]

    for p in patterns:

        if p in password:

            found.append(p)

    return found