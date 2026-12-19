# Jeu "Devine le nombre"
# Auteur : Camille Delfosse

import random


def choisir_nombre():
    """Retourne un nombre aléatoire entre 1 et 100."""
    return random.randint(1, 100)


def demander_nombre():
    """Demande un nombre à l'utilisateur jusqu'à obtenir une saisie valide."""
    while True:
        saisie = input("Ta proposition : ")
        try:
            nombre = int(saisie)
        except ValueError:
            print("Erreur : entre un nombre entier.")
            continue
        if 1 <= nombre <= 100:
            return nombre
        print("Le nombre doit être entre 1 et 100.")


def main():
    nombre_secret = choisir_nombre()
    print("Bienvenue dans le jeu Devine le nombre !")
    print("J'ai choisi un nombre entre 1 et 100.")

    while True:
        proposition = demander_nombre()
        if proposition < nombre_secret:
            print("Plus grand !")
        elif proposition > nombre_secret:
            print("Plus petit !")
        else:
            print("Bravo, tu as trouvé !")
            break


if __name__ == "__main__":
    main()