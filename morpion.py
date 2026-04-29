import os

def afficher_plateau(plateau):
    """Affiche la grille de jeu dans la console."""
    os.system('cls' if os.name == 'nt' else 'clear') # Nettoie la console
    print("   0   1   2")
    for i, ligne in enumerate(plateau):
        print(f"{i}  " + " | ".join(ligne))
        if i < 2:
            print("  ---+---+---")

def verifier_victoire(plateau, joueur):
    """Vérifie si le joueur actuel a gagné."""
    # Vérification des lignes et colonnes
    for i in range(3):
        if all([plateau[i][j] == joueur for j in range(3)]) or \
           all([plateau[j][i] == joueur for j in range(3)]):
            return True
    
    # Vérification des diagonales
    if (plateau[0][0] == plateau[1][1] == plateau[2][2] == joueur) or \
       (plateau[0][2] == plateau[1][1] == plateau[2][0] == joueur):
        return True
    
    return False

def plateau_plein(plateau):
    """Vérifie s'il reste des cases vides."""
    return all([case != " " for ligne in plateau for case in ligne])

def jouer():
    plateau = [[" " for _ in range(3)] for _ in range(3)]
    joueurs = ["X", "O"]
    tour = 0

    while True:
        afficher_plateau(plateau)
        joueur_actuel = joueurs[tour % 2]
        print(f"\nTour du joueur {joueur_actuel}")

        try:
            ligne = int(input("Entrez le numéro de la ligne (0, 1, 2) : "))
            colonne = int(input("Entrez le numéro de la colonne (0, 1, 2) : "))

            if plateau[ligne][colonne] == " ":
                plateau[ligne][colonne] = joueur_actuel
                
                if verifier_victoire(plateau, joueur_actuel):
                    afficher_plateau(plateau)
                    print(f"\nFélicitations ! Le joueur {joueur_actuel} a gagné !")
                    break
                
                if plateau_plein(plateau):
                    afficher_plateau(plateau)
                    print("\nMatch nul !")
                    break
                
                tour += 1
            else:
                print("Cette case est déjà occupée !")
                input("Appuyez sur Entrée pour continuer...")
        except (ValueError, IndexError):
            print("Saisie invalide. Veuillez entrer un chiffre entre 0 et 2.")
            input("Appuyez sur Entrée pour continuer...")

if __name__ == "__main__":
    jouer()