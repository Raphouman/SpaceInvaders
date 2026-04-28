"""
Picard Raphaël et Rossiaud Bastien 3ETI
12/12/2024
document contenant la classe Mur
TODO : None
"""

class Mur :
    def __init__(self, canvas, x,y , image, vie=3) :

        self.canvas = canvas
        self.position_x = x
        self.position_y = y
        self.vie = vie
        self.image = image
        self.mur = self.canvas.create_image(self.position_x, self.position_y, image=self.image)
        self.id = id(self)  # ID unique pour chaque bloc de mur pour assurer le bon déroulement du bloc qui n'a plus de vie

    def prendre_degats(self, degats ):
        """Le mur prend des dégâts. Si sa vie atteint 0, il est détruit.
        in : int (dégats) qui symbolise la collision entre un projectile et le mur
        out : bool qui vérifie si le mur est détruit ou non"""

        self.vie -= degats
        if self.vie <= 0 :
            self.canvas.delete(self.mur)  # Supprimer le mur du canevas, essayer d'appler la fonction supprimer d'au dessus
            return True  # Le mur est détruit
        return False  # Le mur survit



