caesar_dict = {}

alphabet = ["a","b","c","d","e","f","g","h","i","j","k","l",
            "m","n","o","p","q","r","s","t","u","v","w","x","y","z"]

shift = 1

for i in range(len(alphabet)):
    letter = alphabet[i].upper()
    caesar_dict[letter] = alphabet[(i + shift) % 26].upper()

char = input("Enter a single character: ").upper()
print("Caesar cipher for", char, "is:")

for i in range(0, len(char)):
    p = char[i]
    if p in caesar_dict:
        print(caesar_dict[p], end=",")
