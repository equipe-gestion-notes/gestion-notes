from gestion_notes.__main__ import main


def test_affiche_admis_et_ajourne(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nDaouda;8;9\n", encoding="utf-8")
    main([str(fichier)])
    lignes = capsys.readouterr().out.splitlines()
    assert lignes[0].endswith("Admis")
    assert lignes[1].endswith("Ajourné")


def test_etudiant_sans_note_ignore(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nGaston;\n", encoding="utf-8")
    main([str(fichier)])
    sortie = capsys.readouterr().out
    assert "Attention : Gaston n'a aucune note" in sortie
