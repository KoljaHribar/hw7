"""
player.py

This file creates the actors of the game. It defines the basic physical 
rules that apply to everyone (like gravity pulling you down), and then 
it creates specific rules for Fireboy and Watergirl (like which keys 
they listen to).
"""
import pygame
from settings import *

class Player:
    def __init__(self, x, y, color):
        # Creates a solid block for the character's body
        self.image = pygame.Surface((TILE_SIZE * 0.8, TILE_SIZE * 0.8))
        self.image.fill(color)
        
        # A mathematical box that tracks exactly where the player is
        self.rect = self.image.get_rect(topleft=(x, y))
        
        # Movement speeds
        self.velocity_y = 0
        self.is_grounded = False

    def apply_gravity(self):
        """Pulls the player downward a little bit more every single frame."""
        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y

    def update(self, tiles):
        """
        Calculates where the player should be next. 
        Currently only applies gravity, but needs collision math.
        """
        self.apply_gravity()
        # Physics and bumping into walls logic goes here!

class Fireboy(Player):
    """The red character. Listens to the Arrow Keys."""
    def __init__(self, x, y):
        super().__init__(x, y, FIRE_COLOR)

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect

"""
What This File Does
This file handles how characters move and fall (the base Player physics class and the inherited Fireboy / Watergirl classes). 
Because both characters are basically the same shape and obey the same gravity, the base Player code handles the falling math so we don't have to write it twice. 
Then, Fireboy and Watergirl just add their specific colors and keyboard controls on top of those basic rules.

WHAT TO ADD NEXT

IMPLEMENT THE COLLISION MATH (AABB) IN THE update FUNCTION SO THE CHARACTERS STOP FALLING WHEN THEY HIT A FLOOR, AND STOP MOVING LEFT/RIGHT WHEN THEY HIT A WALL.

ADD DEATH LOGIC TO CHECK IF THE PLAYER'S MATH BOX (THE RECTANGLE) IS OVERLAPPING WITH A DANGEROUS HAZARD LIKE LAVA OR POISON.

REPLACE THE BASIC COLORED SQUARES WITH ACTUAL DRAWN IMAGES (SPRITES) AND ADD ANIMATIONS FOR RUNNING AND JUMPING.
"""