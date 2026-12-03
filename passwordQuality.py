password = input("Enter your password: ")
length = len(password)

if 6 <= length <= 12:

    has_upper = False
    has_lower = False
    specials = 0

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif not char.isalnum():
            specials += 1

    if not has_upper:
        print("no capital!")
    if not has_lower:
        print("no lower!")
    if specials < 2:
        print("not enough specials!")

    if has_upper and has_lower and specials >= 2:
        print("Password OK!")

else:
    print("not the right length!")