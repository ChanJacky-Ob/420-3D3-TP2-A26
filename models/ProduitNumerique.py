from models import Feuille
class ProduitNumerique(Feuille):
    """Un jeu ou un DLC individuel."""

    def prix_total(self) -> float:
        return round(self.prix, 2)