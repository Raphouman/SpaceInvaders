"""
Picard Raphaël et Rossiaud Bastien 3ETI
12/12/2024
document contenant la classe AlienManager
TODO : None
"""

import random
from aliens import Alien 
from AlienBonus import AlienBonus

class AlienManager :
    def __init__(self, canvas, largeur, hauteur, image ,image_non_tireur, image_bonus, vaisseau, jeu) :

        self.canvas = canvas
        self.largeur = largeur      #au lieu de reprendre latgeur et hauteur on peut reprendre le canvas (canvas.winfo_width() et canvas.winfo_height())
        self.hauteur = hauteur
        self.image = image
        self.image_non_tireur = image_non_tireur
        self.jeu = jeu #pour modifier la vitesse des aliens directement dans le jeu
        self.image_bonus = image_bonus
        self.vaisseau = vaisseau
        self.aliens = []            #quand on voudra appeler les fonctions de la classe AlienManager dans le main : on mettra self.aliens.fonction() , attention au s à la fin de aliens
        self.aliens_bonus = []
        self.direction = 1  # 1: droite, -1: gauche
        self.creer_aliens()
        self.creer_aliens_bonus(16)

    def supprimer_alien(self, alien) :
        """Supprime un alien de la liste et du canvas.
        in : objet de la classe Alien
        out : None"""
        
        if alien in self.aliens:
            self.aliens.remove(alien)
            self.canvas.delete(alien.alien)  # Supprime l'alien du canvas
            self.canvas.delete(alien.limites)  # Supprime la hitbox du canvas
        if alien in self.aliens_bonus:
            self.aliens_bonus.remove(alien)
            self.canvas.delete(alien.alien)  # Supprime l'alien du canvas
            self.canvas.delete(alien.limites)  # Supprime la hitbox du canvas


    def creer_aliens(self) :        #créer les aliens normal et non tireur
        """Crée une grille d'aliens.
        in : None
        out : None"""

        lignes = 3
        colonnes = 6
        espace_x = self.largeur / (colonnes + 1)
        espace_y = self.hauteur / 15
        non_tireurs = 3  # Nombre d'aliens qui ne tirent pas
        for ligne in range(lignes):
            for colonne in range(colonnes):
                x = (colonne + 1) * espace_x
                y = (ligne + 1) * espace_y
                if non_tireurs > 0:
                    alien = Alien(self.canvas, x, y, self.image_non_tireur, self.jeu, type_alien='non_tireur')
                    non_tireurs -= 1
                else:
                    alien = Alien(self.canvas, x, y, self.image, self.jeu, type_alien='normal')
                self.aliens.append(alien)
    def creer_aliens_bonus(self, FPS) :
        """Créer un alien bonus de manière aléatoire.
        in : int FPS
        out : None"""

        if random.random() < 0.05 * 1/FPS :  # 5% de chance d'apparition divisé par le nombre de FPS vu que chaque ordi a un nombre de FPS différent
            x = 20
            y = 0  # L'alien bonus commence en haut de l'écran
            vy = random.randint(0, 5)  # Vitesse verticale aléatoire
            alien_bonus = AlienBonus(self.canvas, x, y, self.image_bonus, self.jeu, vitesse_x= 2, vitesse_y= vy)          #ici on lui mets une vitesse horizontale de 2 et une vitesse verticale de 3
            self.aliens_bonus.append(alien_bonus)



    def deplacer(self) :
        """fonction qui permet de déplacer les aliens
        in : None
        out : None"""

        bord_atteint = False

        for alien in self.aliens[:] :
            alien.deplacer()  # Déplace l'alien et sa hitbox
            if self.vaisseau_collision_bonus(alien) :               #on vérifie si l'alien touche le vaisseau avec la fonction du bonus mais on met en argument un alien normal
                self.vaisseau.fin_de_partie()  # Fin de la partie si le vaisseau entre en collision avec un alien bonus
            if alien.touche_bord():  # Vérifie si l'alien touche un bord
                bord_atteint = True

        if bord_atteint :
            self.changer_direction_aliens()

        for b in self.aliens_bonus[:] :
            b.deplacer()  # Déplace l'alien bonus et sa hitbox
            if self.vaisseau_collision_bonus(b) :
                self.vaisseau.fin_de_partie()  # Fin de la partie si le vaisseau entre en collision avec l'alien bonus

            # Vérifie si l'alien bonus sort de l'écran
            x, y = b.x, b.y
            if x > self.largeur or y > self.hauteur :
                self.canvas.delete(b.alien)
                self.canvas.delete(b.limites)
                self.aliens_bonus.remove(b)
                


    def vaisseau_collision_bonus(self, alien_bonus) :    #la c'est avec l'alien bonus en argument mais on peut mettre un alien normal aussi
        """Vérifie si le vaisseau entre en collision avec un alien bonus.
        in : objet de la classe AlienBonus
        out : bool"""

        coords_bonus = self.canvas.coords(alien_bonus.limites)  # Coordonnées de l'alien bonus
        vaisseau_coords = self.canvas.coords(self.vaisseau.limites)  # Coordonnées du vaisseau
        # Vérifie si les coordonnées de l'alien bonus sont valides
        if not coords_bonus or len(coords_bonus) != 4 :
            return False

        # Vérifie si les coordonnées du vaisseau sont valides
        if not vaisseau_coords or len(vaisseau_coords) != 4 :
            return False

        # Vérifie si l'alien bonus entre en collision avec le vaisseau
        collision = (
            coords_bonus[2] > vaisseau_coords[0] and  # Droite de l'alien bonus > Gauche du vaisseau
            coords_bonus[0] < vaisseau_coords[2] and  # Gauche de l'alien bonus < Droite du vaisseau
            coords_bonus[3] > vaisseau_coords[1] and  # Bas de l'alien bonus > Haut du vaisseau
            coords_bonus[1] < vaisseau_coords[3]      # Haut de l'alien bonus < Bas du vaisseau
        )
        return collision

    def changer_direction_aliens(self) :
        """ fonction qui permet de changer la direction des aliens
        in : None
        out : None"""
        self.direction = -self.direction

        # Exemple simple pour inverser la direction des aliens
        for alien in self.aliens :
            alien.vitesse_x = -alien.vitesse_x  # Inverser la direction horizontale
            alien.y += 40  # Faire descendre les aliens légèrement
            self.canvas.move(alien.alien, 0, 40)  # le faire descendre graphiquement
            self.canvas.move(alien.limites, 0, 40) #son hitbox aussi
