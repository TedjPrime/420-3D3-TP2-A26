from abc import ABC, abstractmethod


class Composant(ABC):
    """Contrat commun à tous les éléments du catalogue (feuilles et composites)."""

    def __init__(self, id: int, nom: str, description: str,
                 nb_ventes: int, image_url: str):
        self.id = id
        self.nom = nom
        self.description = description
        self.nb_ventes = nb_ventes
        self.image_url = image_url

    @abstractmethod
    def _prix_brut(self) -> float:
        """Prix non arrondi, utilisé pour les calculs intermédiaires."""

    def prix_total(self) -> float:
        return round(self._prix_brut(), 2)

    @abstractmethod
    def nb_items(self) -> int:
        """Nombre de produits individuels contenus (à tous les niveaux)."""

    @abstractmethod
    def est_bundle(self) -> bool:
        """Indique si le composant est un regroupement."""