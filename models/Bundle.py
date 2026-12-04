from models import Composite
class Bundle(Composite):
    """Regroupement de produits ou d'autres bundles avec un rabais."""

    def __init__(
        self,
        id: int,
        nom: str,
        description: str,
        prix: float,
        nb_ventes: int,
        image_url: str,
        rabais: float = 0.0,
    ) -> None:
        super().__init__(id, nom, description, prix, nb_ventes, image_url)
        if not 0 <= rabais <= 1:
            raise ValueError("Le rabais doit être compris entre 0 et 1.")
        self.rabais = rabais

    def prix_total(self) -> float:
        # Chaque enfant calcule son propre prix : l'imbrication est récursive.
        sous_total = sum(enfant.prix_total() for enfant in self.enfants)
        return round(sous_total * (1 - self.rabais), 2)

    def nb_items(self) -> int:
        # Une feuille vaut 1; un bundle additionne récursivement ses enfants.
        return sum(enfant.nb_items() for enfant in self.enfants)

    def est_bundle(self) -> bool:
        return True