"""
Picard Raphaël et Rossiaud Bastien 3ETI
12/12/2024
document contenant la classe MurManager
TODO : None
"""

from murs import Mur

class MurManager :
    def __init__(self, canvas, largeur, hauteur, image) :
        self.canvas = canvas
        self.largeur = largeur
        self.hauteur = hauteur
        self.image = image
        self.murs = []  # Liste des murs
        self.creer_murs()

    def creer_murs(self) :
        """Crée 3 murs composés de petits blocs.
        in : None
        out : None"""

        positions_murs = [50, 350, 650, 950, 1250]  # Positions x des quatres murs
        taille_bloc = 10  # Taille d'un bloc
        espacement_h = 50  # Espacement horizontal entre les blocs
        espacement_v = 20  # Espacement vertical entre les blocs
        hauteur_mur = 2  # Nombre de rangées de blocs
        largeur_mur = 3  # Nombre de colonnes de blocs (par mur)

        for base_x in positions_murs :
            base_y = self.hauteur - 100  # Position verticale des murs
            for row in range(hauteur_mur ):
                for col in range(largeur_mur) :
                    x = base_x + col * (taille_bloc + espacement_h)
                    y = base_y - row * (taille_bloc + espacement_v)
                    mur = Mur(self.canvas, x, y, self.image)
                    self.murs.append(mur)

    def supprimer_mur(self, mur) :
        """Supprime un bloc de mur.
        in : objet appartenant à la classe mur
        out : None"""

        for m in self.murs :
                    if m.id == mur.id :  # Recherche de l'objet exact à supprimer
                        self.murs.remove(m)  # Retirer du tableau des murs
                        self.canvas.delete(m.mur)  # Supprimer l'image du canevas
                        break  # Sortir de la boucle



