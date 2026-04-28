"""
Picard Raphaël et Rossiaud Bastien 3ETI
12/12/2024
document contenant la classe Vaisseau
TODO : None
"""

from tirs import Projectile
import time
from tkinter import Label



class Vaisseau:
    def __init__(self, canvas, largeur, hauteur,image, score_label, vie_label, graphics, jeu):
        self.canvas = canvas
        self.largeur = largeur
        self.hauteur = hauteur
        self.image = image
        self.position_x = largeur // 2
        self.position_y = hauteur - 40
        self.vaisseau = self.canvas.create_image(self.position_x, self.position_y, image=self.image)  
        self.last_shot_time = 0  # Dernière fois où le vaisseau a tiré
        self.shoot_delay = 0.5  # Délai entre les tirs en secondes (par exemple, 0.5 seconde)
        self.vie= 3
        self.score_label = score_label  #partie graphique du score mis à jour
        self.vie_label= vie_label #passé depuis graphics1
        self.graphics = graphics #pour mettre à jour la vie du vaisseau
        self.jeu = jeu


        # Création du rectangle des limites du vaisseau
        # Dimensions du rectangle (par exemple, 100x50 pixels sachant que le vaisseau fait 50x50 pixels)
        self.rect_width = 60
        self.rect_height = 50


        self.limites = self.canvas.create_rectangle(        
            self.position_x - self.rect_width / 2, 
            self.position_y - self.rect_height / 2, 
            self.position_x + self.rect_width / 2, 
            self.position_y + self.rect_height / 2, 
            outline="red", width=3                   
        )                   #on met outline ="" pour ne pas voir les hitboxs

    def deplacer(self, dx):
        """Déplace le vaisseau horizontalement.
        in : un déplacement dx
        out : None"""

        self.position_x += dx

         # Empêche le vaisseau de sortir de l'écran
        self.position_x = max(self.rect_width /2 , min(self.largeur- self.rect_width , self.position_x))
        # Déplace l'image du vaisseau
        self.canvas.coords(self.vaisseau, self.position_x, self.position_y)
        # Déplace le rectangle des limites pour suivre le vaisseau
        self.canvas.coords(
            self.limites,
            self.position_x - self.rect_width / 2,  # Coin supérieur gauche
            self.position_y - self.rect_height / 2,  # Coin supérieur gauche
            self.position_x + self.rect_width / 2,  # Coin inférieur droit
            self.position_y + self.rect_height / 2   # Coin inférieur droit
        )



    def tirer(self):
        """Tirer un projectile si le délai entre les tirs est respecté.
        in : None
        out : objet de la classe Projectile"""

        current_time = time.time()  # Temps actuel en secondes
        if current_time - self.last_shot_time >= self.shoot_delay:
            # Si le délai est respecté, on tire un projectile
            self.last_shot_time = current_time  # Mettre à jour le temps du dernier tir
            # Créer et lancer le projectile (ajuste x, y selon le vaisseau)
            return Projectile(self.canvas, self.vaisseau, direction=-1)
        else:
            # Si le délai n'est pas respecté, ne rien faire (pas de tir)
            return None
        
    def get_coords(self):
        """Retourne les coordonnées du cadre du vaisseau.
        in : None
        out : int (coordonnées de l'objet demandé)"""
        
        x, y = self.canvas.coords(self.limites)
        return x - self.largeur / 2, y - self.hauteur / 2, x + self.largeur / 2, y + self.hauteur / 2
    

    def perdre_vie(self):
        """
        Réduit le nombre de vies du vaisseau et met à jour l'affichage.
        Si le nombre de vies atteint 0, déclenche la fin du jeu.
        in : None
        out : None
        """

        if self.vie != float('inf'):
            if self.vie > 0:
                self.vie -= 1
                self.mettre_a_jour_vie()

            if self.vie <= 0:
                self.fin_de_partie()
        else:
            self.mettre_a_jour_vie()

    def mettre_a_jour_vie(self):
        """Met à jour l'affichage de la vie du vaisseau.
        in : None
        out : None"""

        self.graphics.update_vies(self.vie)  # Mettre à jour l'affichage de la vie du vaisseau

    def fin_de_partie(self):
        """Affiche un message de fin de partie.
        in : None
        out : None"""

        self.jeu.afficher_game_over()  # Afficher un message de fin de partie 
        self.canvas.update()
        self.jeu.game_over = True
        # Arrêter le jeu ou d'autres actions de fin de jeu (par exemple, arrêter les animations, etc.)
        self.canvas.after(2000, self.jeu.afficher_menu)  # ouvre le menu après 2 seconde après la fin de partie

    def update_score(self, points):     #quand le vaisseau touche un mur ca lui enleve 10 points
        """Met à jour le score du joueur.
        in : int (les points du joueurs)
        out : None"""

        score = int(self.score_label["text"].split(":")[1].strip())
        score += points
        self.score_label.config(text=f"Score: {score}")