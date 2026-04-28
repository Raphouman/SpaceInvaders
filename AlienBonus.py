"""
Picard Raphaël et Rossiaud Bastien 3ETI
12/12/2024
document contenant la classe AlienBonus
TODO : None
"""

from aliens import Alien

class AlienBonus(Alien) :
    def __init__(self, canvas, x, y, image, jeu, vitesse_x, vitesse_y) : #on peut metre une vitesse en y si on veut qu'il descende
        super().__init__(canvas, x, y, image, jeu, type_alien='bonus')
        self.vitesse_x = vitesse_x
        self.vitesse_y = vitesse_y
        
        # print(f"Alien bonus créé à la position ({x}, {y})")  # Afficher la position de l'alien bonus créé

    def deplacer(self) :
        """Déplace l'alien bonus avec un mouvement plus lent ou vertical.
        in : None
        out : None"""
        
        self.x += self.vitesse_x
        self.y += self.vitesse_y
        self.canvas.move(self.alien, self.vitesse_x, self.vitesse_y)
        self.canvas.move(self.limites, self.vitesse_x, self.vitesse_y)
        
        # Ce bonus peut descendre lentement ou se déplacer horizontalement à une vitesse différente
        #if self.touche_bord():
            #self.vitesse_x = -self.vitesse_x  # Inverser la direction si l'alien touche un bord
