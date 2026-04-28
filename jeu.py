"""
Picard Raphaël et Rossiaud Bastien 3ETI
12/12/2024
document contenant la classe Jeu
TODO : None
"""

from graphics import Graphics
from vaisseau import Vaisseau
from AlienManager import AlienManager
from MurManager import MurManager
import random
from PIL import Image, ImageTk

# --- Configuration ---
LARGEUR = 1600
HAUTEUR = 900
PROJECTILE_ALIEN_PROBA = 0.005  # Probabilité qu'un alien tire à chaque frame


class Jeu:
    def __init__(self):
        """
        Initialise le jeu Space Invaders.
        
        Crée la partie graphique, charge les images, initialise les éléments du jeu
        et configure les événements clavier.
        """
        # Partie graphique
        self.graphics = Graphics(LARGEUR, HAUTEUR, self)
        self.canvas = self.graphics.canvas  # Raccourci pour simplifier l'accès
        # self.graphics.lier_jeu(self)  # Lier l'instance de jeu à l'interface graphique (moyen de ne pas mettre jeu en argument de lancer_jeu pour éviter une Fatale Error)
        self.graphics.jeu = self  # Lier l'instance de jeu à l'instance de graphics pour le vaisseau et pour modifier la vitesse des aliens en jeu

        # Chargement des images
        self.image_vaisseau = ImageTk.PhotoImage(Image.open("images/vaisseau.png").resize((50, 50)))
        self.image_alien = ImageTk.PhotoImage(Image.open("images/alien.png").resize((50, 40)))
        self.image_alien_non_tireur = ImageTk.PhotoImage(Image.open("images/alien_non_tireur.png").resize((50, 40)))
        self.image_mur = ImageTk.PhotoImage(Image.open("images/mur.png").resize((50, 20)))
        self.image_alien_bonus = ImageTk.PhotoImage(Image.open("images/alien_bonus.png").resize((50, 40)))

        # Initialisation des éléments du jeu
        self.vaisseau = None
        self.aliens = None
        self.aliens_bonus = []  # Liste des aliens bonus liée à celle de la classe AlienManager à la ligne 328
        self.murs = None
        self.projectiles_joueur = []
        self.projectiles_aliens = []
        self.score = 0
        self.vie = 3
        self.game_over = False
        self.en_pause = False  # pour afficher le menu en pleine partie, indique si le jeu est en pause
        self.after_id = None  # Identifiant pour gérer les appels after, et ne pas avoir de problème avec les update multiples quand on relance le jeu
        # Initialisation de la vitesse des aliens
        self.vitesse = 3  # Vitesse initiale des aliens selon l'axe x (qui pourra etre modifié en jeu avec les touches "+" et "-")




        # Événements clavier
        # self.graphics.root.bind("<Left>", lambda e: self.vaisseau.deplacer(-20))
        self.graphics.root.bind("<KeyPress-Left>", lambda e: self.vaisseau.deplacer(-20))
        # self.graphics.root.bind("<KeyRelease-Left>", lambda e: self.vaisseau.arreter())
        self.graphics.root.bind("<KeyPress-Right>", lambda e: self.vaisseau.deplacer(20))
        self.graphics.root.bind("<KeyPress-space>", lambda e: self.tirer_projectile())
        self.graphics.root.bind("<Escape>", lambda e: self.afficher_menu())
        self.graphics.root.bind("<KeyPress-v>", lambda e: self.ajouter_vie())  # la touche "V" pour ajouter une vie
        self.graphics.root.bind("<KeyPress-equal>", lambda e: self.augmenter_vitesse_aliens())  # Ajout de la touche "+" pour augmenter la vitesse des aliens
        self.graphics.root.bind("<KeyPress-minus>", lambda e: self.diminuer_vitesse_aliens())  # Ajout de la touche "-" pour diminuer la vitesse des aliens

        


        # Charger le menu principal au démarrage
        self.graphics.afficher_menu()
        self.graphics.menu_frame.pack()  # Afficher le menu principal

    def commencer_partie(self, infinite_life =False):
        """
        Démarre une nouvelle partie.
        int : bool (infinite_life)
        out : None
        """

        # Annuler toute boucle existante car la fonction commencer partie fait aussi pour "recommencer  une partie"
        self.annuler_after()  # Annule la boucle en cours

        # Effacer tout ce qui est sur le canevas
        self.canvas.delete("all")

        # Afficher et Mettre à jour/redéssiner le score et la vie à chaque nouvelle partie
        self.score=0    #on le remet à 0 ici pour ne pas qu'il affiche au début de la partie(jusqu à modification) le score final de la partie d'avant au lieu de 0
    
        self.graphics.score_text = self.canvas.create_text(10, 10, anchor="nw", fill="white", font=("Arial", 30), text=f"Score: {self.score}")  #initialise le score du vaisseau
        self.graphics.update_score(self.score)
        # Dans __init__
        if infinite_life:
            self.vie = float('inf')  # Configurer les vies infinies des le départ pour chaque partie recommencée
        self.graphics.vie_text = self.canvas.create_text(10, 70, anchor="nw", fill="red", font=("Arial", 30), text=f"Vies: {self.vie}" )    #initialise la vie du vaisseau  (pour l'affichage ca sera dans la classe vaisseau dans la fonction perdre_vie())
        self.graphics.update_vies(self.vie)

    
       # Initialiser les éléments du jeu
        self.vaisseau = Vaisseau(self.canvas, LARGEUR, HAUTEUR, self.image_vaisseau, self.graphics.score_text, self.graphics.vie_text, self.graphics, self)
        if infinite_life:
            self.vaisseau.vie = float('inf')  # Configurer les vies infinies
        self.aliens = AlienManager(self.canvas, LARGEUR, HAUTEUR, self.image_alien,self.image_alien_non_tireur, self.image_alien_bonus, self.vaisseau, self)
        self.murs = MurManager(self.canvas, LARGEUR, HAUTEUR, self.image_mur)
        self.projectiles_joueur = []
        self.projectiles_aliens = []

        self.vitesse = 3  # Vitesse initiale des aliens selon l'axe x (qui pourra etre modifié en jeu avec les touches "+" et "-")
        self.score = 0
        self.game_over = False
        self.en_pause = False

        # Lancer la boucle de jeu
        self.run()

    def ajouter_vie(self):
        """
        Ajoute une vie au vaisseau.
        """
        if self.vaisseau.vie != float('inf'):
            self.vaisseau.vie += 1
            self.update_vies(self.vaisseau.vie)

    def augmenter_vitesse_aliens(self):
        """
        Augmente la vitesse des aliens.
        """
        self.vitesse += 1
        for alien in self.aliens.aliens:
            alien.vitesse_x = self.vitesse

    def diminuer_vitesse_aliens(self):
        """
        Diminue la vitesse des aliens.
        """
        
        if self.vitesse > 1:
            self.vitesse -= 1
            for alien in self.aliens.aliens:
                alien.vitesse_x = self.vitesse
            

    def quitter_jeu(self):
        """
        Quitte proprement le jeu.
        in : None
        out : None
        """

        self.graphics.root.quit()


    def tirer_projectile(self):
        """Le vaisseau tire un projectile.
            Crée un nouveau projectile et l'ajoute à la liste des projectiles du joueur.
            in : None
            out  : None
        """

        if not self.game_over:
            projectile = self.vaisseau.tirer()  #essaye de tirer un projectile (il fait attention au délai ici)
            if projectile:  # Ajouter le projectile à la liste et faire avancer le jeu comme d'habitude
                self.projectiles_joueur.append(projectile)

    def collision_projectile_alien(self, projectile, alien):
        """
        Vérifie la collision entre un projectile et un alien.
        in : objets (un de la classe Projectile et un de la classe Alien)
        Out : Bool( True si le projectile touche l'alien, sinon False.)
        """

        coords_proj = self.graphics.canvas.coords(projectile.projectile) #donc 4 car rectangle
        coords_alien = self.graphics.canvas.coords(alien.limites) #donc 4 car limite=hitbox rectangle rouge

        if not coords_proj or not coords_alien:
            return False
        elif projectile.direction == -1 : 
            # Coordonnées du projectile
            x_proj1, y_proj1, x_proj2, y_proj2 = coords_proj

            # Coordonnées de l'alien
            x_alien1, y_alien1, x_alien2, y_alien2 = coords_alien

            # Vérification de la collision : le projectile doit se trouver à l'intérieur des limites de l'alien
            return (
                x_proj2 > x_alien1 and x_proj1 < x_alien2  # Le projectile touche horizontalement
                and y_proj2 > y_alien1 and y_proj1 < y_alien2  # Le projectile touche verticalement
            )

    def collision_projectile_mur(self, projectile, mur, joueur=False):
        """
        Vérifie la collision entre un projectile et un mur.
        in : objets (un de la classe Projectile et un de la classe Mur)
        out : Bool ( True si le projectile touche le mur, sinon False.)
        """

        coords_proj = self.graphics.canvas.coords(projectile.projectile)
        coords_mur = self.graphics.canvas.coords(mur.mur)

        if not coords_proj or not coords_mur:
            return False

        x_proj, y_proj = coords_proj[0], coords_proj[1]
        x_mur, y_mur = coords_mur[0], coords_mur[1]
        largeur_mur = 50
        hauteur_mur = 20

        collision = (
            x_proj > x_mur - largeur_mur / 2
            and x_proj < x_mur + largeur_mur / 2
            and y_proj > y_mur - hauteur_mur / 2
            and y_proj < y_mur + hauteur_mur / 2
        )
        if collision and joueur:    #si on a appeler la fonction (dans deplacer projectile et que joueur=true en argument)
            self.score -= 10
            self.graphics.update_score(self.score)

        return collision
    

    def deplacer_projectiles(self):
        """
        Déplace tous les projectiles et vérifie les collisions avec les murs et les aliens.
    
        Supprime les projectiles qui sortent de l'écran ou qui touchent un mur ou un alien.
        in : None
        out : None
        """

        projectiles_a_supprimer = []

        # Déplacer et gérer les projectiles des aliens
        for projectile in self.projectiles_aliens:
            if self.projectile_hors_ecran(projectile):
                projectiles_a_supprimer.append(projectile)
            else:
                projectile.deplacer(5)
                self.verifier_collisions(projectile, projectiles_a_supprimer)
                coords = self.canvas.coords(projectile)

        # Déplacer et gérer les projectiles du joueur
        for projectile in self.projectiles_joueur:
            if self.projectile_hors_ecran(projectile):
                projectiles_a_supprimer.append(projectile)
            else:
                projectile.deplacer(5)
                self.verifier_collisions(projectile, projectiles_a_supprimer,joueur=True)   #on ajoute un argument joueur pour dire que c'est le joueur qui a tiré et donc que si il touche un mur il perd des points
                coords = self.canvas.coords(projectile)

        # Supprimer les projectiles détruits
        for projectile in projectiles_a_supprimer:
            self.canvas.delete(projectile.projectile)
            self.supprimer_projectile(projectile)

    def projectile_hors_ecran(self, projectile):
        """
        Vérifie si un projectile est hors de l'écran.
        In : objet de la classe Projectile
        out : Bool(True si le projectile est hors de l'écran, sinon False.)
        """

        coords = self.canvas.coords(projectile.projectile)
        if not coords:
            return True  # Considérons-le comme hors écran
        _, y1, _, y2 = coords
        hors_ecran = y2 < 0 or y1 > self.canvas.winfo_height()
        return hors_ecran
        #return not coords or coords[1] < 0 or coords[1] > HAUTEUR

    def aliens_tirent(self):
        """
        Les aliens tirent aléatoirement.
        
        Chaque alien a une probabilité de tirer un projectile à chaque frame.

        in : None
        out : None
        """

        for alien in self.aliens.aliens:
            if random.random() < PROJECTILE_ALIEN_PROBA:
                projectile = alien.tirer()
                if projectile:
                    self.projectiles_aliens.append(projectile)

    def _verifier_collision_vaisseau(self, projectile):
        """Vérifie la collision entre un projectile et le vaisseau.
        in : objet de la classe Projectile
        out : Bool"""
        coords_proj = self.canvas.coords(projectile.projectile)
        #coords_vaisseau = self.canvas.coords(self.vaisseau.vaisseau)

        # Vérifier si les coordonnées du projectile sont valides
        if not coords_proj or len(coords_proj) != 4:
            return False
        
        # Coordonnées du rectangle rouge (limites du vaisseau)
        vaisseau_coords = self.canvas.coords(self.vaisseau.limites)  # Utiliser la méthode get_coords qui est dans la classe vaisseau, pour obtenir les coordonnées des limites de la zone de collision du vaisseau

        # Vérifie si les coordonnées du vaisseau sont valides
        if not vaisseau_coords or len(vaisseau_coords) != 4:
            return False
        

        # Vérifie si le projectile entre en collision avec le vaisseau
        # Vérification de l'intersection entre les rectangles
        collision = (
            coords_proj[2] > vaisseau_coords[0] and  # Droite du projectile > Gauche du vaisseau
            coords_proj[0] < vaisseau_coords[2] and  # Gauche du projectile < Droite du vaisseau
            coords_proj[3] > vaisseau_coords[1] and  # Bas du projectile > Haut du vaisseau
            coords_proj[1] < vaisseau_coords[3]      # Haut du projectile < Bas du vaisseau
        )
        return collision 
    

    def verifier_collisions(self, projectile, projectiles_a_supprimer, joueur= False):  #si ca appel avec joueur=True alors il perdra des points si il touche un mur

        """
        Vérifie les collisions entre les projectiles et les autres éléments du jeu.
        
        Gère les collisions entre les projectiles du joueur et les aliens, ainsi que
        les collisions entre les projectiles des aliens et le vaisseau ou les murs.

        in : objets (classe Projectile), liste (projectiles_a_supprimer)
        out : None
        """
        
        coords_proj=self.canvas.coords(projectile.projectile)
        # Vérifie le nombre de valeurs retournées par coords
        if len(coords_proj) == 2:           #normalement ce sera 4 coordonnées vu que c'est des rectangles
            x_proj, y_proj = coords_proj[0], coords_proj[1]
        elif len(coords_proj) == 4:
            x_proj, y_proj = coords_proj[0],coords_proj[1]  # Utilise les deux premières valeurs si c'est un rectangle comme les projectiles par exemple
        else:
            return


        # Vérifie les collisions avec les aliens
        for alien in self.aliens.aliens:
            """x_alien, y_alien = self.canvas.coords(alien.alien)"""

            if self.collision_projectile_alien(projectile, alien):
                # Si collision, l'alien et le projectile sont supprimés
                projectiles_a_supprimer.append(projectile)
                self.canvas.delete(projectile.projectile)
                self.aliens.supprimer_alien(alien)
                if alien.obtenir_type() == 'non_tireur':
                    self.score += 15
                elif alien.obtenir_type() == 'normal':
                    self.score += 25
                self.graphics.update_score(self.score)
                self.win()
                break

  
        # Vérifie les collisions avec les aliens bonus
        for alien_bonus in self.aliens.aliens_bonus:        #self.aliens.aliens_bonus est la liste des aliens bonus de la classe alien mise a jour !!!!!           
            if self.collision_projectile_alien(projectile, alien_bonus):
                # Si collision, l'alien et le projectile sont supprimés
                projectiles_a_supprimer.append(projectile)
                self.canvas.delete(projectile.projectile)
                self.canvas.delete(alien_bonus.alien)
                self.aliens.supprimer_alien(alien_bonus)
                self.score += 200                           #le bonus rapporte 200 points
                self.graphics.update_score(self.score)
                self.win()
                break

            if self.aliens.vaisseau_collision_bonus(alien_bonus):  # Collision avec le vaisseau
                self.vaisseau.fin_de_partie()  # Fin de la partie si collision avec l'alien bonus


        # Vérifie les collisions avec les murs
        for mur in self.murs.murs:
            if self.collision_projectile_mur(projectile, mur,joueur):   #paramètre joeur donc si appelé avec joueur=True alors il perdra des points si il touche un mur
                if mur.prendre_degats(1):  # Si le mur est détruit
                    self.murs.murs.remove(mur)  # Supprimer le mur
                projectiles_a_supprimer.append(projectile)
                self.canvas.delete(projectile.projectile)

        #Vérifie si un tir ennemi touche le vaisseau.
        if not joueur and self._verifier_collision_vaisseau(projectile):  # Cette méthode doit vérifier la collision entre le tir et le vaisseau
            self.vaisseau.perdre_vie()  # Appeler la méthode pour perdre une vie
            projectiles_a_supprimer.append(projectile)  # Supprimer le projectile après la collision
            self.canvas.delete(projectile.projectile)  # Supprimer le tir ennemi graphiquement
        else:
            pass

    def supprimer_projectile(self, projectile):
        """
        Supprime un projectile de la liste des projectiles.
        
        Enlève le projectile de la liste des projectiles du joueur ou des aliens.

        in : objet de la classe Projectile
        out : None
        """

        if projectile in self.projectiles_joueur:
            self.projectiles_joueur.remove(projectile)
        elif projectile in self.projectiles_aliens:
            self.projectiles_aliens.remove(projectile)
        projectile.supprimer()

    def run(self):
        """
        Boucle principale du jeu.
        
        Met à jour les éléments du jeu et planifie la prochaine mise à jour.
        In : None
        Out : None
        """

        if not self.game_over:
            self.win()  # Vérifie si tous les aliens sont détruits
            self.deplacer_projectiles()
            self.aliens.deplacer()
            self.aliens_tirent()
            self.aliens.creer_aliens_bonus(16)
            self.after_id = self.graphics.root.after(16, self.run)  # Enregistre l'appel actif


    def afficher_win(self):
        """
        Affiche le message de victoire.
        
        Affiche "Vous avez gagné !" au centre de l'écran et empêche toute nouvelle action.

        In : None
        out : None
        """

        self.canvas.create_text(self.canvas.winfo_width() / 2, self.canvas.winfo_height() / 4, 
                                fill="green", font=("Arial", 100), text="Vous avez gagné !"
        )
        #self.game_over = True ??

    def win(self):
        """
        Vérifie si tous les aliens sont détruits. Si c'est le cas, affiche un message de victoire.
        in : None
        out : None
        """

        # Vérifie si la liste des aliens est vide
        if not self.aliens.aliens and not self.aliens.aliens_bonus:  # Si la liste est vide, cela signifie qu'il n'y a plus d'aliens
            self.afficher_win() # Affiche le message de victoire
            self.canvas.update()
            self.game_over = True #pour l'instant ca permet d'afficher le score a la fin
            # Arrêter le jeu ou d'autres actions de fin de jeu (par exemple, arrêter les animations, etc.)
            self.canvas.after(2000, self.afficher_menu)  # ouvre le menu après 2 seconde après la fin de partie


    def afficher_game_over(self):
        """
        Affiche le message de fin de jeu.
        
        Affiche "Game Over" au centre de l'écran et empêche toute nouvelle action.

        in : None
        out : None
        """
        self.canvas.create_text(self.canvas.winfo_width() / 2, self.canvas.winfo_height() / 4, 
                                fill="red", font=("Arial", 100), text="Game Over"
        )
        self.game_over = True

    
    def afficher_menu(self):        #menu pause
        """
        Affiche le menu principal et met le jeu en pause.

        in : None
        out : None
        """

        self.mettre_en_pause()
        self.graphics.afficher_menu()

    def mettre_en_pause(self):
        """
        Met le jeu en pause.

        in : None
        out : None
        """
        self.en_pause = True
        self.annuler_after()  # Annule la boucle en cours

    def reprendre_jeu(self):
        """
        Reprend le jeu après une pause.

        in : None
        out : None
        """

        self.en_pause = False
        if not self.after_id:  # Si aucune boucle n'est active
            self.run()  # Relance la boucle de jeu

    def annuler_after(self):
        """fonction qui annule les relances multiples
        in : None
        out : None"""

        if self.after_id is not None:  # S'il y a un appel actif
            self.graphics.root.after_cancel(self.after_id)  # Annule l'appel
            self.after_id = None  # Réinitialise l'identifiant

    def update_vies(self, vies):
        """
        Met à jour l'affichage des vies.
        
        Args:
            vies (int): Le nouveau nombre de vies à afficher.
        out : None
        """

        if vies == float('inf'):
            vies_affichage = "∞"
        else:
            vies_affichage = str(vies)
        self.graphics.update_vies(vies_affichage)
