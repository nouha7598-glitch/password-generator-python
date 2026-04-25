import random
import string

def generate_password(length, use_symbols):
    if use_symbols:
        characters = string.ascii_letters + string.digits + string.punctuation
    else:
        characters = string.ascii_letters + string.digits

    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password


print("=== Générateur de mot de passe ===")

try:
    length = int(input("Longueur du mot de passe : "))

    if length < 4:
        print("Erreur : la longueur doit être au moins 4.")
    else:
        choice = input("Inclure des symboles ? (oui/non) : ").lower()

        if choice == "oui":
            use_symbols = True
        else:
            use_symbols = False

        password = generate_password(length, use_symbols)

        print("\nMot de passe généré :", password)

        # option bonus : sauvegarde dans un fichier
        save = input("Sauvegarder dans un fichier ? (oui/non) : ").lower()

        if save == "oui":
            file = open("passwords.txt", "a")
            file.write(password + "\n")
            file.close()
            print("Mot de passe sauvegardé dans passwords.txt")

except ValueError:
    print("Erreur : tu dois entrer un nombre.")