from gestion_notes.stats import ecart, mediane, taux_reussite


def test_ecart():
    assert ecart([8, 12, 17]) == 9


def test_mediane():
    assert mediane([12, 8, 17]) == 12
    assert mediane([8, 10, 12, 14]) == 11


def test_taux_reussite():
    assert taux_reussite([9, 10, 12, 15]) == 0.75
