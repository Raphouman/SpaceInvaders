"""
Space Invaders
Par : Picard Raphaël et Rossiaud Bastien 3ETI
Lieu : CPE LYON
Date de rendu : 12/12/2024
Codé en : Python sur VSCode

Ce document contenant le code principal. A lancer pour lancer le jeu.
L'objectif de ce programme est de recréer le jeu Space Invaders en utilisant le module Tkinter.
Le jeu consiste à détruire les aliens qui descendent progressivement vers le vaisseau du joueur, tout en évitant les tirs ennemis et en récupérant des bonus avant que les aliens n'arrivent sur le vaisseau.
Plusieures situations mènent soit à la victoire soit à la défaite du joueur.

TODO : None
"""


import jeu as j

if __name__ == "__main__" :
    jeu = j.Jeu()  # Instanciation de l'objet Jeu
    jeu.graphics.root.mainloop()  # Lancer la boucle principale Tkinter

