from abc import ABC, abstractmethod
class Composant(ABC):
    """Contrat commun à tous les éléments du catalogue."""

    def __init__(
        self,
        id: int,
        nom: str,
        description: str,
        prix: float,
        nb_ventes: int,
        image_url: str,
    ) -> None:
        self.id = id
        self.nom = nom
        self.description = description
        self.prix = prix
        self.nb_ventes = nb_ventes
        self.image_url = image_url

    @abstractmethod
    def prix_total(self) -> float:
        """Retourne le prix final de ce composant."""

    @abstractmethod
    def nb_items(self) -> int:
        """Retourne le nombre de produits individuels contenus."""

    @abstractmethod
    def est_bundle(self) -> bool:
        """Indique si le composant est un bundle."""

    def ajouter(self, composant: "Composant") -> None:
        """Les feuilles ne peuvent pas contenir d'autres composants."""
        raise TypeError("Un produit individuel ne peut pas contenir d'enfants.")

    def retirer(self, composant: "Composant") -> None:
        """Les feuilles ne peuvent pas contenir d'autres composants."""
        raise TypeError("Un produit individuel ne peut pas contenir d'enfants.")