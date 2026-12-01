"""Statistiques simples sur une liste de notes."""


def ecart(notes):
    """Écart entre la meilleure et la moins bonne note."""
    return max(notes) - min(notes)


def mediane(notes):
    """Valeur du milieu de la liste triée (moyenne des deux du milieu si la taille est paire)."""
    triees = sorted(notes)
    milieu = len(triees) // 2
    if len(triees) % 2:
        return triees[milieu]
    return (triees[milieu - 1] + triees[milieu]) / 2


def taux_reussite(moyennes):
    """Part des étudiants admis (moyenne >= 10), entre 0 et 1."""
    return sum(1 for m in moyennes if m >= 10) / len(moyennes)


def nombre_admis(moyennes):
    """Nombre d'étudiants admis (moyenne >= 10)."""
    taux = sum(1 for m in moyennes if m > 10) / len(moyennes)
    return round(taux * len(moyennes))