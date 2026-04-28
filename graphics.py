"""
Picard Raphaël et Rossiaud Bastien 3ETI
12/12/2024
document contenant la classe Graphics
TODO : None
"""

import tkinter as tk 
#from tkinter import ttk    #pour les styles du menu, pour l'instant ça ne marche pas
from tkinter import Tk , Label         #images du vaisseau et fond d'écran...
from PIL import Image, ImageTk



class Graphics:
    def __init__(self, largeur, hauteur, jeu):
        """
        Initialise la fenêtre graphique et le canevas pour le jeu Space Invaders.
        
        Args:
            largeur (int): La largeur de la fenêtre.
            hauteur (int): La hauteur de la fenêtre.
        """
        self.largeur = largeur
        self.hauteur = hauteur

        self.root = tk.Tk()
        self.root.title("Space Invaders")

        # Référence au jeu (initialement None)
        self.jeu = jeu
        self.createUHD()
        
        

            
    def createUHD(self):
        """fonction qui crée l'interface graphique
        in : None
        out : None"""



         # Charger l'image de fond
        try:
            self.background_image = ImageTk.PhotoImage(Image.open("images/bgspace.png").resize((self.largeur, self.hauteur)))
        except Exception as e:
            print(f"Erreur lors du chargement de l'image de fond : {e}")
            self.background_image = None

        self.canvas = tk.Canvas(self.root, width=self.largeur, height=self.hauteur, bg="black")
        self.canvas.pack()  # Afficher le canevas

        # Afficher l'image de fond sur le canevas
        if self.background_image:
            self.canvas.create_image(0, 0, anchor="nw", image=self.background_image)
            self.canvas.image = self.background_image  # Conserver une référence à l'image

        self.root.attributes("-fullscreen", True)  # Active le mode plein écran

        
        # Score
        self.score_text = self.canvas.create_text(10, 10, anchor="nw", fill="blue", font=("Arial", 50), text="Score: 0")
        # Affichage de la vie du vaisseau, juste en dessous du score se fera dans la classe vaisseau
        
        # Initialisation du label pour afficher les vies et le score
        self.vie_text = self.canvas.create_text(10, 70, anchor="nw", fill="red", font=("Arial", 50), text="Vies: 3")
        
        # Frame pour le menu principal initialement visible
        self.menu_frame = tk.Frame(self.root, bg="black")
        self.menu_frame.pack(fill="both", expand=True)

        # Bouton "Reprendre la partie"
        self.reprendre_button = None  # Le bouton est initialement None pour ne pas en recréer un à chaque fois qu'on affiche le menu

        # Bouton (label) "afficher le score à la fin du jeu"
        self.score_final_label = None  # Le bouton est initialement None pour ne pas en recréer un à chaque fois qu'on affiche le menu

        # Bouton pour commencer une partie
        self.start_button = tk.Button(
            self.menu_frame,
            text="Commencer une partie",
            font=("Arial", 40),
            command=self.lancer_jeu,
            bg="white", 
            fg="blue",
            relief="flat",  # Bouton sans bord
            activebackground="#45a049",  # Changement de couleur au survol
            activeforeground="white",  # Couleur du texte au survol
            padx=30, pady=20,  # Padding pour l'agrandissement
            bd=0,  # Pas de bordure
            highlightthickness=0,  # Enlever le contour lors du focus
            cursor="hand2"  # Curseur en forme de main au survol
        )
        self.start_button.pack(pady=20)

        # Bouton pour quitter
        self.quit_button = tk.Button(
            self.menu_frame,
            text="Quitter",
            font=("Arial", 40),
            command=self.root.quit,
            bg="white", 
            fg="red",
            relief="flat",  # Bouton sans bord
            activebackground="#e53935",  # Changement de couleur au survol
            activeforeground="white",  # Couleur du texte au survol
            padx=30, pady=20,  # Padding pour l'agrandissement
            bd=0,  # Pas de bordure
            highlightthickness=0,  # Enlever le contour lors du focus
            cursor="hand2"  # Curseur en forme de main au survol
        )
        self.quit_button.pack(pady=20)

        # Menu déroulant
        self.options_menu = tk.Menubutton(
            self.menu_frame,
            text="Options",
            font=("Arial", 40),
            bg="blue",
            fg="white",
            relief="flat",
            bd=5
        )
        self.options_menu.menu = tk.Menu(self.options_menu, tearoff=0 ,bg="light blue", fg="black", activebackground="darkblue", activeforeground="white")
        self.options_menu["menu"] = self.options_menu.menu
        
        # Ajout d'options dans le menu déroulant
        self.options_menu.menu.add_command(label="Normal", command=self.option_1)
        self.options_menu.menu.add_command(label="Infinite Life", command=self.option_2)
        self.options_menu.menu.add_command(label="Règles du jeu", command=self.option_3)  # Ajout de l'option pour afficher les règles
        self.options_menu.menu.add_separator()
        self.options_menu.menu.add_command(label="Quitter", command=self.root.quit)
    
        self.options_menu.pack(pady=20)

        # Label pour afficher les règles du jeu
        self.regles_label = tk.Label(self.menu_frame, text="", font=("Arial", 20), bg="black", fg="white", wraplength=800)
        self.regles_label.pack(pady=20)

    def lancer_jeu(self):
        """
        Lance le jeu en affichant le canevas principal et en cachant le menu.
        Args:
        jeu (Jeu): L'instance du jeu pour démarrer la partie.
        out : None
        """
        # Réinitialiser le canevas pour effacer l'ancien jeu
        self.canvas.delete("all")  # Efface tout sur le canevas pour le boutton démarrer une partie du menu pause
        if self.background_image:
            self.canvas.create_image(0, 0, anchor="nw", image=self.background_image)  # Recrée l'image de fond
            self.canvas.image = self.background_image  # Conserver une référence à l'image
        self.menu_frame.pack_forget()  # Cacher le menu principal
        self.canvas.pack()  # Afficher le canevas principal
        self.jeu.commencer_partie(infinite_life = False)  # Appeler la méthode pour démarrer la partie

    def lancer_jeu_infinite_life(self):
        """
        Méthode pour commencer une nouvelle partie avec vies infinies
        in : None
        out : None
        """
        self.canvas.delete("all")  # Efface tout sur le canevas
        if self.background_image:
            self.canvas.create_image(0, 0, anchor="nw", image=self.background_image)  # Recrée l'image de fond
            self.canvas.image = self.background_image  # Conserver une référence à l'image
        self.menu_frame.pack_forget()  # Cacher le menu
        self.canvas.pack()  # Afficher de nouveau le canevas
        self.jeu.commencer_partie(infinite_life=True)  # Appeler la méthode pour commencer la partie dans l'objet Jeu

    def option_1(self):
        """
        Action pour l'option 1 du menu.
        in : None
        out : None
        """
        self.lancer_jeu()
        self.jeu.infinite_life = False

    def option_2(self):
        """
        Action pour l'option 2 du menu.
        in : None
        out : None
        """
        self.lancer_jeu_infinite_life()
        self.jeu.infinite_life = True

    def option_3(self):
        """
        Affiche les règles du jeu et les touches de base et magiques.
        in : None
        out : None
        """
        regles = (
            "Règles du jeu:\n"
            "1. Utilisez les flèches gauche et droite pour déplacer le vaisseau.\n"
            "2. Appuyez sur la barre d'espace pour tirer des projectiles.\n"
            "3. Détruisez tous les aliens pour gagner, y compris les aliens bonus.\n"
            "4. Évitez les projectiles des aliens, et si touchez un alien avec votre vaisseau, ce sera perdu ! \n"
            "\nTouches magiques:\n"
            "1. Appuyez sur 'V' pour ajouter une vie.\n"
            "2. Appuyez sur '+' pour augmenter la vitesse des aliens.\n"
            "3. Appuyez sur '-' pour diminuer la vitesse des aliens.\n"
            "4. Appuyez sur 'échap' pour mettre le jeu en pause.\n"
        )
        self.regles_label.config(text=regles)

    def update_score(self, score): #met a jour le score
        """
        Met à jour le score affiché.
        
        Args:
            score (int): Le nouveau score à afficher.
        out : None
        """
        self.canvas.itemconfig(self.score_text, text=f"Score: {score}")

    def update_vies(self, vies):           #met à jour la vie du vaisseau
        """Met à jour l'affichage de la vie du vaisseau.
        in : int (nombres de vie du joueur)
        out : None"""
        self.canvas.itemconfig(self.vie_text, text=f"Vies: {vies}")
        self.canvas.update_idletasks()  
        
    def afficher_menu(self):         #menu pause
        """
        Affiche le menu principal avec un bouton pour reprendre la partie si le jeu est en pause seulement.
        in : None
        out : None
        """
        
        self.canvas.pack_forget()  # Cacher le canevas principal
        self.menu_frame.pack(fill="both", expand=True)  # Afficher le menu

        # Supprime le bouton "Reprendre la partie" s'il existe déjà
        if self.reprendre_button:
            self.reprendre_button.pack_forget()
        
        
        # Si le jeu est en pause, ajouter le bouton "Reprendre la partie"
        if self.jeu.en_pause and not self.jeu.game_over:
            self.reprendre_button = tk.Button(
                self.menu_frame, text="Reprendre la partie", font=("Arial", 40),
                command=self.reprendre_partie, bg="blue", fg="white"
            )
            self.reprendre_button.pack(pady=20)

        # Si le jeu est terminé, afficher le score final
        if self.score_final_label:
            self.score_final_label.pack_forget()

        if self.jeu.game_over:
            score_final = self.jeu.score
            self.score_final_label = tk.Label(
            self.menu_frame, text=f"Score Final: {score_final}", font=("Arial", 40),
            bg="black", fg="white"
            )
            self.score_final_label.pack(pady=20)
        
    def reprendre_partie(self):
        """
        Méthode pour reprendre la partie en cours 
        in : None
        out : None
        """
        self.jeu.en_pause = False
        self.menu_frame.pack_forget()  # Cacher le menu
        self.canvas.pack()  # Afficher de nouveau le canevas
        self.jeu.reprendre_jeu()  # Appeler la méthode pour reprendre la partie dans l'objet Jeu



