import csv
import random
import os

# ----------- Chemin complet du fichier CSV -----------
chemin_fichier = r"C:\Users\but-info\Documents\Semestre 1\BUT INFO\S1.02 SAE - Comparaison d'approches algorithmiques\python_trirapide\gros_resultat.csv"

# ----------- Nombre de nombres à générer -----------
taille = 64_000  # 1 million de nombres (modifiable)

# ----------- Génération du CSV -----------

if not os.path.exists(chemin_fichier):  # évite de recréer si déjà existant
    print("Génération du fichier CSV vertical...")
    with open(chemin_fichier, "w", newline='', encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=';')
        for _ in range(taille):
            writer.writerow([random.randint(0, 10_000_000)])  # chaque nombre sur sa propre ligne
    print("Fichier CSV créé :", chemin_fichier)
else:
    print("Le fichier CSV existe déjà :", chemin_fichier)
