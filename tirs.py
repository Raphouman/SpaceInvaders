"""
Picard Raphaël et Rossiaud Bastien 3ETI
12/12/2024
document contenant la classe Tir
TODO : None
"""

class Projectile :
    def __init__(self, canvas, tireur, direction, largeur_projectile=7, hauteur_projectile=15) :
        self.canvas = canvas
        self.direction = direction  # direction doit être un entier, 1 ou -1, et non une chaîne de caractères.
        self.largeur_projectile = largeur_projectile
        self.hauteur_projectile = hauteur_projectile

        """self.projectile = canvas.create_rectangle(x, y, x + largeur_projectile, y + hauteur_projectile, fill="red")"""

        # Obtenir les coordonnées du tireur (image du vaisseau ou autre)
        x, y = canvas.coords(tireur)  # tireur ici est l'image (vaisseau, alien, etc.) 

        # Calcul du centre de l'image pour le tir
        if canvas.type(tireur) == 'image' :
            bbox = canvas.bbox(tireur)
            centre_x = (bbox[0] + bbox[2]) / 2
            centre_y = (bbox[1] + bbox[3]) / 2

        else:
            centre_x, centre_y = x, y

        # Position initiale du projectile
        if direction == -1 :  # Tir vers le haut donc tir du vaisseau
            self.projectile = canvas.create_rectangle(
                centre_x - largeur_projectile / 2,
                centre_y - hauteur_projectile,
                centre_x + largeur_projectile / 2,
                centre_y,
                fill="red"
            )
        elif direction == 1 :  # Tir vers le bas donc tir de l'alien
            self.projectile = canvas.create_rectangle(
                centre_x - largeur_projectile / 2,
                centre_y,
                centre_x + largeur_projectile / 2,
                centre_y + hauteur_projectile,
                fill="green"
            )
        
    def deplacer(self, distance) :
        """Déplace le projectile sur l'axe y selon la direction.
        in : distance (un entier) par laquelle on veut déplacer le projectile
        out : None"""

        if isinstance(distance, (int, float)) and isinstance(self.direction, (int, float)):  # Vérification des types
            self.canvas.move(self.projectile, 0, self.direction * distance)  # Déplacement sur l'axe y


    def supprimer(self) : 
        """Supprime le projectile du canvas.
        in : None
        out : None"""

        self.canvas.delete(self.projectile)


    def est_hors_ecran(self):
        """vérifie si le tir est en dehors de l'écran
        in : None
        out :bool"""

        _, y1, _, y2 = self.canvas.coords(self.projectile)
        return y2 < 0 or y1 > self.canvas.winfo_height()
    

    def collision(self, autre_objet) :
        """fonction qui vérifie les collisions avec un autre_objet
        in : un objet d'une autre classe
        out : bool si les coordonnées ne sont pas identiques"""

        coords_projectile = self.canvas.coords(self.projectile)
        coords_objet = self.canvas.coords(
            autre_objet.alien if hasattr(autre_objet, 'alien') else autre_objet.vaisseau
            )

        if not coords_projectile or not coords_objet :
            return False

        x1, y1, x2, y2 = coords_projectile
        x3, y3, x4, y4 = coords_objet

        collision = not (x2 < x3 or x1 > x4 or y2 < y3 or y1 > y4)
        return collision

