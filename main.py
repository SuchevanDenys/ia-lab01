from util.calcule import distanta_manhattan_manual
from scipy.spatial.distance import cityblock

def incarca_vectori(cale_fisier):
    """
    Citeste doi vectori numerici dintr-un fisier text.

    Fisierul trebuie sa contina doua linii,
    fiecare linie avand valori separate prin spatiu.

    Args:
        cale_fisier (str): Calea catre fisierul .txt.

    Returns:
        tuple: Doua liste de tip float (v1, v2).
    """
    with open(cale_fisier, 'r') as f:
        linii = f.readlines()
        v1 = [float(x) for x in linii[0].split()]
        v2 = [float(x) for x in linii[1].split()]
    return v1, v2


if __name__ == "__main__":
    try:
        v1, v2 = incarca_vectori("date.txt")
        
        rezultat_manual = distanta_manhattan_manual(v1, v2)
        rezultat_scipy = cityblock(v1, v2)
        
        print(f"Vector 1: {v1}")
        print(f"Vector 2: {v2}")
        print(f"Distanta Manhattan (Manual): {rezultat_manual}")
        print(f"Distanta Manhattan (SciPy): {rezultat_scipy}")
        
    except FileNotFoundError:
        print("Eroare: Fisierul date.txt nu a fost gasit.")