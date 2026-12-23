
import unittest
import json

from film import Film, favoris_to_json, favoris_from_json


class TestFilm(unittest.TestCase):

    def setUp(self):
        self.film = Film("Inception", "Christopher Nolan", 2010, 8.8)

    def test_creation_film(self):
        self.assertEqual(self.film.titre, "Inception")
        self.assertEqual(self.film.note, 8.8)

    def test_immuabilite(self):
        with self.assertRaises(AttributeError):
            self.film.note = 9.5

    def test_est_classique(self):
        classique = Film("Titanic", "James Cameron", 1997, 7.9)
        recent = Film("Dune", "Denis Villeneuve", 2021, 8.2)

        self.assertTrue(classique.est_classique())
        self.assertFalse(recent.est_classique())

    def test_to_json(self):
        resultat = json.loads(self.film.to_json())

        self.assertEqual(resultat["titre"], "Inception")
        self.assertEqual(resultat["annee"], 2010)

    def test_from_json(self):
        texte = '{"titre": "Interstellar", "realisateur": "Christopher Nolan", "annee": 2014, "note": 8.7}'
        film = Film.from_json(texte)

        self.assertEqual(film.titre, "Interstellar")
        self.assertEqual(film.note, 8.7)

    def test_comparaison(self):
        film1 = Film("Film A", "Realisateur A", 2000, 6.5)
        film2 = Film("Film B", "Realisateur B", 2005, 9.0)

        self.assertLess(film1, film2)

    def test_tri_films(self):
        films = [
            Film("Film A", "A", 2000, 8.5),
            Film("Film B", "B", 2001, 6.0),
            Film("Film C", "C", 2002, 9.0)
        ]

        films_tries = sorted(films)

        self.assertEqual(
            [film.note for film in films_tries],
            [6.0, 8.5, 9.0]
        )

    def test_note_invalide(self):
        with self.assertRaises(ValueError):
            Film("Film", "Réalisateur", 2020, 11)

        with self.assertRaises(ValueError):
            Film("Film", "Réalisateur", 2020, -1)

    def test_types_invalides(self):
        with self.assertRaises(TypeError):
            Film("Film", "Réalisateur", "2020", 8.0)

        with self.assertRaises(TypeError):
            Film("Film", "Réalisateur", 2020, "8.0")

    def test_champs_vides(self):
        with self.assertRaises(ValueError):
            Film("", "Réalisateur", 2020, 8.0)

        with self.assertRaises(ValueError):
            Film("Film", "", 2020, 8.0)

    def test_favoris_json(self):
        films = [
            Film("Inception", "Christopher Nolan", 2010, 8.8),
            Film("Titanic", "James Cameron", 1997, 7.9)
        ]

        texte = favoris_to_json(films)
        films_recharges = favoris_from_json(texte)

        self.assertEqual(films, films_recharges)


if __name__ == "__main__":
    unittest.main()
