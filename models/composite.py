from models import Composant
class Composite(Composant):
    """Composant qui peut contenir des feuilles ou d'autres composites."""

    def __init__(
        self,
        id: int,
        nom: str,
        description: str,
        prix: float,
        nb_ventes: int,
        image_url: str,
    ) -> None:
        super().__init__(id, nom, description, prix, nb_ventes, image_url)
        self.enfants: list[Composant] = []

    def ajouter(self, composant: Composant) -> None:
        if not isinstance(composant, Composant):
            raise TypeError("Un bundle doit contenir un composant du catalogue.")
        if composant is self:
            raise ValueError("Un bundle ne peut pas se contenir lui-même.")
        self.enfants.append(composant)

    def retirer(self, composant: Composant) -> None:
        self.enfants.remove(composant)
