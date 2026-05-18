import csv
import random
import time  # <- module pour mesurer le temps

# ----------- Fonction pour lire le CSV -----------
def lire_csv(chemin):
    tableau = []
    try:
        with open(chemin, newline='', encoding="utf-8") as fichier:
            lecteur = csv.reader(fichier, delimiter=';')
            for ligne in lecteur:
                if ligne:  # ignore les lignes vides
                    tableau.append([int(x) for x in ligne])
    except FileNotFoundError:
        print("Erreur : fichier non trouvé !")
    except ValueError as e:
        print("Erreur : impossible de convertir en entier :", e)
    return tableau

# ----------- Algorithme de tri rapide (QuickSort) -----------
def quicksort(lst, croissant=True):
    if len(lst) <= 1:
        return lst
    pivot = lst[0]
    gauche = [x for x in lst[1:] if x <= pivot] if croissant else [x for x in lst[1:] if x >= pivot]
    droite = [x for x in lst[1:] if x > pivot] if croissant else [x for x in lst[1:] if x < pivot]
    return quicksort(gauche, croissant) + [pivot] + quicksort(droite, croissant)

# ----------- Fonction pour appliquer le tri sur tout le CSV -----------
def trier_tableau(tableau, choix):
    tableau_trie = []
    for ligne in tableau:
        if choix == 1:  # Tri aléatoire
            tmp = ligne.copy()
            random.shuffle(tmp)
            tableau_trie.append(tmp)
        elif choix == 2:  # Tri croissant
            tableau_trie.append(quicksort(ligne, croissant=True))
        elif choix == 3:  # Tri décroissant
            tableau_trie.append(quicksort(ligne, croissant=False))
    return tableau_trie

# ----------- Programme principal -----------
chemin_fichier = r"C:\Users\but-info\Documents\Semestre 1\BUT INFO\S1.02 SAE - Comparaison d'approches algorithmiques\python_trirapide\python brouillon\gros_resultat.csv1"
tableau = lire_csv(chemin_fichier)

if not tableau:
    print("Le tableau est vide ou le fichier est incorrect.")
else:
    print("Choisis le type de tri :")
    print("1 - Tri aléatoire")
    print("2 - Tri croissant")
    print("3 - Tri décroissant")
    choix = int(input("Votre choix : "))

    if choix not in [1, 2, 3]:
        print("Choix invalide !")
    else:
        # ----------- Chronométrage du tri -----------
        debut = time.time()  # temps de départ
        tableau_trie = trier_tableau(tableau, choix)
        fin = time.time()    # temps de fin

        duree = fin - debut

        
        print(f"\nTemps écoulé pour le tri : {duree:.6f} secondes")
