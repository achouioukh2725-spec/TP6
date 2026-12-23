
from dataclasses import dataclass, asdict, replace
import json


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    # Conversion en JSON
    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    # Retourner un nouveau livre avec un prix réduit
    def promo(self, prix_reduit):
        if prix_reduit <= 0 or prix_reduit >= self.prix:
            raise ValueError("Prix réduit invalide.")

        return replace(self, prix=prix_reduit)


# Charger un livre depuis une chaîne JSON
def charger_json(chaine):
    donnees = json.loads(chaine)
    return Livre(**donnees)


# Comparer deux livres selon leur prix
def comparer_prix(livre1, livre2):
    return sorted([livre1, livre2], key=lambda livre: livre.prix)


# Programme principal
if __name__ == "__main__":

    livre1 = Livre("1984", "George Orwell", 1949, 9.90)
    livre2 = Livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, 12.50)

    # Affichage JSON
    print("=== Conversion JSON ===")
    print(livre1.to_json())

    # Promotion
    print("\n=== Promotion ===")
    livre_promo = livre1.promo(7.90)
    print(livre_promo.to_json())

    # Objet original inchangé
    print("Prix original :", livre1.prix)

    # Chargement JSON
    print("\n=== Chargement JSON ===")
    livre3 = charger_json(livre1.to_json())
    print(livre3)

    # Comparaison
    print("\n=== Comparaison des prix ===")
    for livre in comparer_prix(livre1, livre2):
        print(livre.titre, ":", livre.prix, "€")
