words=[

"india",

"welcome",

"dragon",

"summer",

"mukul",

"football",

"admin"

]


def dictionary(password):

    password=password.lower()

    detected=[]

    for word in words:

        if word in password:

            detected.append(word)

    return detected