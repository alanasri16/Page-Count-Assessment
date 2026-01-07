"""
Page Count - Drawing Book

Solution simple sans simulation.

"""



def pageCount(n: int, p: int) -> int:
    # Nombre de tours depuis le début
    tours_debut = p // 2

    # Nombre de tours depuis la fin
    tours_fin = (n // 2) - (p // 2)

    return min(tours_debut, tours_fin)



def pageCountMultiple(n: int, targets: list[int]) -> list[int]:
    total_double_pages = n // 2
    resultats = []

    for page in targets:
        tours_debut = page // 2
        tours_fin = total_double_pages - (page // 2)
        resultats.append(min(tours_debut, tours_fin))

    return resultats
