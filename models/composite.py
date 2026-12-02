from abc import ABC

from .composant import Composant


class Composite(Composant, ABC):
    """Composant regroupant des enfants (feuilles ou autres composites).

    Les calculs sont délégués récursivement aux enfants : aucune vérification
    de type ni boucle imbriquée n'est nécessaire.
    """

    def __init__(self, id: int, nom: str, description: str,
                 nb_ventes: int, image_url: str, rabais: float = 0.0):
        super().__init__(id, nom, description, nb_ventes, image_url)
        self.rabais = rabais
        self.enfants: list[Composant] = []

    def ajouter(self, enfant: Composant) -> None:
        self.enfants.append(enfant)

    def retirer(self, enfant: Composant) -> None:
        self.enfants.remove(enfant)

    def _prix_brut(self) -> float:
        total = sum(enfant._prix_brut() for enfant in self.enfants)
        return total * (1 - self.rabais)

    def nb_items(self) -> int:
        return sum(enfant.nb_items() for enfant in self.enfants)

    def est_bundle(self) -> bool:
        return True