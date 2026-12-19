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


def jouer_une_partie():
    """Déroule une partie complète."""
    nombre_secret = choisir_nombre()
    essais = 0
    print("J'ai choisi un nombre entre 1 et 100.")

    while True:
        proposition = demander_nombre()
        essais += 1
        if proposition < nombre_secret:
            print("Plus grand !")
        elif proposition > nombre_secret:
            print("Plus petit !")
        else:
            print(f"Bravo, tu as trouvé {nombre_secret} en {essais} essai(s) !")
            break


def main():
    print("Bienvenue dans le jeu Devine le nombre !")
    while True:
        jouer_une_partie()
        rejouer = input("Veux-tu rejouer ? (o/n) : ").lower()
        if rejouer != "o":
            print("Merci d'avoir joué, à bientôt !")
            break


if __name__ == "__main__":
    main()