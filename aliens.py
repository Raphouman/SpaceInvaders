"""
Picard Raphaël et Rossiaud Bastien 3ETI
12/12/2024
document contenant la classe Alien
TODO : None
"""
#TODO ; suppr l'alien bonus lorsqu'il sort de l'écran

from tirs import Projectile 

class Alien :
    def __init__(self, canvas, x, y, image, jeu, type_alien='normal') :
        self.canvas = canvas
        self.x = x  # Position initiale en X
        self.y = y  # Position initiale en Y
        self.image = image
        self.jeu = jeu
        self.type_alien = type_alien
        self.alien = self.canvas.create_image(self.x, self.y, image=self.image, anchor="nw")        #quand on voudra appeler les fonctions de la classe Alien dans le main : on mettra self.alien.fonction() , pas de s à la fin de alien
        
        self.rect_width = 50
        self.rect_height = 40

        self.limites = self.canvas.create_rectangle(
            self.x - self.rect_width / 2 + 25 ,   # Décalage à gauche
            self.y - self.rect_height / 2 +20,  # Décalage vers le haut
            self.x + self.rect_width / 2 +25,  # Largeur de la hitbox
            self.y + self.rect_height / 2 +20,  # Hauteur de la hitbox
            outline="red", width=3  # Visible uniquement pour le débogage
        )
        self.vitesse_x = abs(jeu.vitesse)  # vitesse horizontale de l'alien
        self.vitesse_y = 0  # Vitesse verticale, par défaut 0 pour un alien normal
        self.direction = 1  # 1: droite, -1: gauche

    def obtenir_type(self) :
        """Retourne le type de l'alien.
        in : None
        out : renvoie le type d'alien que c'est"""

        return self.type_alien

    def obtenir_position(self) :
        """Retourne la position de l'alien (x, y).
        in : None
        out : la position de l'alien"""

        return self.x, self.y

    def tirer(self) :
        """Crée un projectile tiré par l'alien.
        in : None
        out : renvoie un objet projectile"""

        if self.obtenir_type() in ['normal', 'bonus']:
                x, y = self.obtenir_position()  # Obtient la position de l'alien
                return Projectile(self.canvas, self.alien, direction=1)  # direction=1 pour tirer vers le bas
        return None


    def deplacer(self) :
        """fonction qui permet aux aliens de se déplacer
        in : None
        out : None"""

        self.x += self.vitesse_x *  self.direction #sinon la vitesse si on la modifie deviendra négative lorsque les aliens toucheront le bord
        self.y += self.vitesse_y
        

        #bouger l'image de l'alien et sa hitbox
        self.canvas.move(self.alien, self.vitesse_x * self.direction, self.vitesse_y) # de meme ici
        self.canvas.move(self.limites, self.vitesse_x * self.direction, self.vitesse_y)

        # Vérification des bords pour inverser la direction
        
        """self.canvas.coords(
            self.limites,
            self.x - self.rect_width / 2,  # Coin supérieur gauche
            self.y - self.rect_height / 2,  # Coin supérieur gauche
            self.x + self.rect_width / 2,  # Coin inférieur droit
            self.y + self.rect_height / 2   # Coin inférieur droit
        )
        if self.touche_bord():
            self.vitesse_x = -self.vitesse_x
            self.y += 40"""


    def touche_bord(self) :
        """fonction qui vérifie si l'alien touche le bord du canvas
        in : None
        out : bool d'un or
        """
        canvas_width = self.canvas.winfo_width()
        x1, _, x2, _ = self.canvas.bbox(self.alien)  # Utilisation de bbox
        return x2 >= canvas_width or x1 <= 0

    
    def obtenir_type(self) :
        """Retourne le type de l'alien (normal dans ce cas).
        in : None
        out : str ("normal")"""

        return "normal"

