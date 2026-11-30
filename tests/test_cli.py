from gestion_notes.__main__ import main


def test_affiche_admis_et_ajourne(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nDaouda;8;9\n", encoding="utf-8")
    main([str(fichier)])
    lignes = capsys.readouterr().out.splitlines()
    assert lignes[0].endswith("Admis")
    assert lignes[1].endswith("Ajourné")
