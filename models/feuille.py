from models import Composant
class Feuille(Composant):
    """Composant terminal : un produit qui ne contient aucun enfant."""

    def nb_items(self) -> int:
        return 1

    def est_bundle(self) -> bool:
        return False