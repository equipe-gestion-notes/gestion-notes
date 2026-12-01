from gestion_notes.classement import trier

LIGNES = [(1, "Carine", 17.0), (2, "Abena", 13.0), (3, "Daouda", 9.0)]


def test_tri_par_moyenne_par_defaut():
    assert trier(LIGNES) == LIGNES


def test_tri_par_nom():
    assert [nom for _, nom, _ in trier(LIGNES, "nom")] == ["Abena", "Carine", "Daouda"]
