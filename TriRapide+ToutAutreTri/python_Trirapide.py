import csv

tableau = []

try:
    with open(r"C:\Users\but-info\Documents\Semestre 1\BUT INFO\S1.02 SAE - Comparaison d'approches algorithmiques\python_trirapide\python brouillon\gros_resultat.csv",
              newline='', encoding="utf-8") as fichier:
        lecteur = csv.reader(fichier, delimiter=';')
        for ligne in lecteur:
            if ligne:  # Ignore les lignes vides
                tableau.append([int(x) for x in ligne])
except FileNotFoundError:
    print("Erreur : le fichier n'a pas été trouvé ! Vérifie le chemin.")
except ValueError as e:
    print("Erreur : impossible de convertir en entier :", e)
except Exception as e:
    print("Une autre erreur est survenue :", e)

print("Tableau :", tableau)
