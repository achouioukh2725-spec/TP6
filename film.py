
from dataclasses import dataclass
import json


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")

        if not isinstance(self.realisateur, str) or not self.realisateur.strip():
            raise ValueError("Le réalisateur doit être une chaîne non vide.")

        if isinstance(self.annee, bool) or not isinstance(self.annee, int):
            raise TypeError("L'année doit être un entier.")

        if isinstance(self.note, bool) or not isinstance(self.note, (int, float)):
            raise TypeError("La note doit être un nombre.")

        if not 0 <= self.note <= 10:
            raise ValueError("La note doit être comprise entre 0 et 10.")

    def to_json(self):
        return json.dumps({
            "titre": self.titre,
            "realisateur": self.realisateur,
            "annee": self.annee,
            "note": self.note
        }, ensure_ascii=False)

    def est_classique(self):
        return self.annee < 2000

    @classmethod
    def from_json(cls, texte_json):
        donnees = json.loads(texte_json)
        return cls(**donnees)

    def __lt__(self, autre):
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note


def favoris_to_json(favoris):
    return json.dumps(
        [json.loads(film.to_json()) for film in favoris],
        ensure_ascii=False
    )


def favoris_from_json(texte_json):
    donnees = json.loads(texte_json)
    return [Film(**film) for film in donnees]
