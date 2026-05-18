import random
import time
import csv
import sys

sys.setrecursionlimit(10**7)

# ===================== TRI RAPIDE =====================
def tri_rapide(tab, gauche, droite):
    if gauche < droite:
        pivot_index = (gauche + droite) // 2
        tab[pivot_index], tab[droite] = tab[droite], tab[pivot_index]

        pivot = tab[droite]
        i = gauche
        for j in range(gauche, droite):
            if tab[j] <= pivot:
                tab[i], tab[j] = tab[j], tab[i]
                i += 1

        tab[i], tab[droite] = tab[droite], tab[i]
        tri_rapide(tab, gauche, i - 1)
        tri_rapide(tab, i + 1, droite)

# ===================== AUTRES TRIS =====================
def tri_bulle(tab):
    n = len(tab)
    for i in range(n):
        for j in range(0, n - i - 1):
            if tab[j] > tab[j + 1]:
                tab[j], tab[j + 1] = tab[j + 1], tab[j]

def tri_selection(tab):
    n = len(tab)
    for i in range(n):
        min_i = i
        for j in range(i + 1, n):
            if tab[j] < tab[min_i]:
                min_i = j
        tab[i], tab[min_i] = tab[min_i], tab[i]

def tri_insertion(tab):
    for i in range(1, len(tab)):
        cle = tab[i]
        j = i - 1
        while j >= 0 and tab[j] > cle:
            tab[j + 1] = tab[j]
            j -= 1
        tab[j + 1] = cle

def tri_fusion(tab):
    if len(tab) > 1:
        m = len(tab) // 2
        g = tab[:m]
        d = tab[m:]

        tri_fusion(g)
        tri_fusion(d)

        i = j = k = 0
        while i < len(g) and j < len(d):
            if g[i] < d[j]:
                tab[k] = g[i]
                i += 1
            else:
                tab[k] = d[j]
                j += 1
            k += 1

        while i < len(g):
            tab[k] = g[i]
            i += 1
            k += 1

        while j < len(d):
            tab[k] = d[j]
            j += 1
            k += 1

# ===================== CAS =====================
def aleatoire(n):
    return [random.randint(0, 100000) for _ in range(n)]

def meilleur(n):
    t = aleatoire(n)
    tri_rapide(t, 0, n - 1)
    return t

def pire(n):
    t = aleatoire(n)
    tri_rapide(t, 0, n - 1)
    t.reverse()
    return t

# ===================== MAIN =====================
def main():
    chemin = r"C:\Users\but-info\Documents\Semestre 1\BUT INFO\S1.02 SAE - Comparaison d'approches algorithmiques\python_trirapide\PYTHON TEST\GRANDresultats.csv"

    with open(chemin, "w", newline="") as f:
        writer = csv.writer(f, delimiter=';')

        writer.writerow([
            "taille", "cas",
            "tri_bulle", "tri_fusion",
            "tri_insertion", "tri_rapide", "tri_selection"
        ])

        taille = 500
        while taille <= 64000:
            print(f"\n--- Taille {taille} ---")
            for nom_cas, gen in [("meilleur", meilleur), ("moyen", aleatoire), ("pire", pire)]:
                print(f"Cas {nom_cas}...")
                base = gen(taille)

                def mesurer(fonction):
                    tab = base.copy()
                    debut = time.perf_counter()
                    fonction(tab)
                    return round(time.perf_counter() - debut, 6)

                t_bulle = mesurer(tri_bulle)
                t_fusion = mesurer(tri_fusion)
                t_insertion = mesurer(tri_insertion)
                t_rapide = mesurer(lambda t: tri_rapide(t, 0, len(t) - 1))
                t_selection = mesurer(tri_selection)

                writer.writerow([
                    taille, nom_cas,
                    t_bulle, t_fusion,
                    t_insertion, t_rapide, t_selection
                ])

            taille *= 2

    print("\nCSV COMPLET généré :", chemin)

if __name__ == "__main__":
    main()
