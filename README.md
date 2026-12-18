# Comparaison d'algorithmes de tri

Projet de BUT Informatique (SAÉ 1.02, *Comparaison d'approches algorithmiques*).
Cinq algorithmes de tri classiques sont implémentés en Python, puis chronométrés sur des
tableaux de 500 à 64 000 éléments, dans trois cas : meilleur, moyen et pire.

## Algorithmes

| Algorithme | Complexité moyenne | Pire cas |
|---|---|---|
| Tri à bulles | O(n²) | O(n²) |
| Tri par sélection | O(n²) | O(n²) |
| Tri par insertion | O(n²) | O(n²) |
| Tri fusion | O(n log n) | O(n log n) |
| Tri rapide (pivot au milieu) | O(n log n) | O(n²) |

## Résultats (64 000 éléments, en secondes)

| Cas | Bulles | Sélection | Insertion | Fusion | Rapide |
|---|---|---|---|---|---|
| Meilleur (déjà trié) | 165,8 | 176,5 | 0,017 | 0,349 | 0,186 |
| Moyen (aléatoire) | 156,8 | 81,1 | 66,5 | 0,234 | 0,081 |
| Pire (ordre inverse) | 203,9 | 84,6 | 139,5 | 0,115 | 0,057 |

Ce qu'on observe :

- Les tris quadratiques deviennent inutilisables au-delà de quelques dizaines de milliers d'éléments.
- Le tri par insertion est le plus rapide sur un tableau déjà trié : il ne fait qu'un passage.
- Le tri rapide reste le plus rapide dans les cas moyen et pire, grâce au pivot pris au milieu.

Toutes les mesures sont dans `TriRapide+ToutAutreTri/AutreTri/GRANDresultats.csv`.

## Organisation

```
TriRapide+ToutAutreTri/
├── AutreTri/
│   ├── AutreTri+Rapide.py        # les 5 tris + benchmark, écrit GRANDresultats.csv
│   └── GRANDresultats.csv        # temps mesurés (taille ; cas ; temps par tri)
├── python_csv_gene.py            # génère un CSV de 64 000 entiers aléatoires
├── python_Trirapide.py           # lecture du CSV
├── python_tout_les_trirapide.py  # tri rapide sur le CSV, croissant ou décroissant, chronométré
└── gros_resultat.csv             # données d'entrée générées
```

## Lancer

Python 3, aucune dépendance externe.

```bash
cd TriRapide+ToutAutreTri/AutreTri
python AutreTri+Rapide.py
```

Les scripts contiennent des chemins absolus Windows (`C:\Users\but-info\...`).
Remplacez-les par un chemin relatif, par exemple `"GRANDresultats.csv"`, avant de lancer.

Le benchmark complet prend plusieurs minutes : les tris quadratiques dépassent 2 minutes chacun à 64 000 éléments.

## Auteur

Sébastien Mardaus, BUT Informatique, IUT de Créteil-Vitry.
