import pygame
import time
import random
import math

from image_loading import *
from functools import lru_cache


pygame.init()

screen_width = 1600
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Robin In Space")


'''
class BlackHole(pygame.sprite.Sprite):
    def __init__(self, center, layers):
        pygame.sprite.Sprite.__init__(self)

        self.center = center
        self.layers = []


        for img, backwards in layers:
            # Precompute all rotations (0–359 degrees)
            rotated_frames = [pygame.transform.rotate(img, angle) for angle in range(0, 360)]
            speed = -3 if backwards else 3

            self.layers.append({
                "frames": rotated_frames,    # store all rotated versions
                "angle_index": random.randint(0, 359),
                "speed": speed,
            })

    def update(self):
        for layer in self.layers:
            layer["angle_index"] = (layer["angle_index"] + layer["speed"]) % 360

    def draw(self, surface):
        for layer in self.layers:
            frame = layer["frames"][layer["angle_index"]]
            rect = frame.get_rect(center=self.center)
            surface.blit(frame, rect)

'''


'''



class BlackHole(pygame.sprite.Sprite):

    def __init__(self, center, layers):
        
        pygame.sprite.Sprite.__init__(self)

        self.center = center
        self.layers = []
        self.layers_rect = []


        for img, backwards in layers:

            self.layers.append({

                "image": img,
                "angle": random.randint(0, 360),
                "speed": -3 if backwards else 3,
                
            })

        

    def update(self):

        for layer in self.layers:

            layer["angle"] = (layer["angle"] + layer["speed"]) % 360



    def draw(self, surface):

        for layer in self.layers:

            rotated = pygame.transform.rotate(layer["image"], layer["angle"])            
            rect = rotated.get_rect(center=self.center)
            self.layers_rect.append(rect) 
            surface.blit(rotated, rect)

'''

class BlackHole(pygame.sprite.Sprite):

    def __init__ (self):

        pygame.sprite.Sprite.__init__(self)

        self.image = black_hole_png
        self.rect = self.image.get_rect(center = (400,400))
        self.angle = random.randint(0,360)
        self.rect.x = screen_width



    def turn_slide(self):


        self.angle += 1

        if self.angle >= 360:

            self.angle = 0
            
        self.rect.x -=5

    def display(self):

        rotated =  pygame.transform.rotate(self.image, self.angle)
        rotated_rect = rotated.get_rect(center=self.rect.center)
       
        screen.blit(rotated, rotated_rect )

        self.turn_slide()


