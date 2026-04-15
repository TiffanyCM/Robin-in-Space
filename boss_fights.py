import pygame 
import math
import random
import time
from mechanics import Player
from image_loading import *

pygame.init()

small_font_size = 20

screen_width = 1600
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Robin In Space")


class BossDefaultBullet(pygame.sprite.Sprite):

    def __init__(self,x,y,bullet_speed):

        pygame.sprite.Sprite.__init__(self)

        self.image = bird_poop_png
        self.rect = self.image.get_rect()

        self.mask = pygame.mask.from_surface(self.image)
        self.rect.x = x
        self.rect.y = y

        self.bullet_speed = bullet_speed

    def shoot(self):

        self.rect.x -= self.bullet_speed 

        if self.rect.right < 0:

            self.kill()


    def display(self):

            screen.blit(self.image, (self.rect.x, self.rect.y))



class Boss1EggBullet(pygame.sprite.Sprite):

    egg_bullet_shot = 0

    def __init__(self,x,y,angled_tripple_shot, tripple_shot_angle_turned):

        pygame.sprite.Sprite.__init__(self)    

        self.image = boss_bird_1_egg_bullet_png
        
        self.rect = self.image.get_rect(center = self.image.get_size())

        self.mask = pygame.mask.from_surface(self.image)

        self.rect.x = x
        self.rect.y = y

        self.angle = random.randint(0,360)

        self.bullet_speed = 25

        self.splitting = False
        self.shot_num = 0

        self.angled_tripple_shot = angled_tripple_shot
        self.tripple_shot_angle_turned = tripple_shot_angle_turned


    def turn(self):

        self.angle += 10

        if self.angle >= 360:

            self.angle = 0        

    def shoot(self):


        if self.angled_tripple_shot == False:

            self.rect.x -= self.bullet_speed

        if self.angled_tripple_shot == True:

            if self.tripple_shot_angle_turned == 300:

                self.rect.x -= self.bullet_speed
                self.rect.y -= self.bullet_speed // 2 

            elif self.tripple_shot_angle_turned == 240:

                self.rect.x -= self.bullet_speed
                self.rect.y += self.bullet_speed // 2  

        if self.rect.right < 0:
            self.kill()

    def display(self):

            
        rotated =  pygame.transform.rotate(self.image, self.angle)
        rotated_rect = rotated.get_rect(center=self.rect.center)

        screen.blit(rotated, rotated_rect)

        self.turn()

class BossBird1(pygame.sprite.Sprite):

    def __init__ (self,player):

        pygame.sprite.Sprite.__init__(self)

        self.image = boss_bird_1_png
        self.mask = pygame.mask.from_surface(self.image)

        self.rect = self.image.get_rect()
        self.rect.midleft = (1250,00)
        self.rect.x = screen_width
        self.rect.y = 0

        #1250 health
        
        self.progress_bar_image = empty_progress_bar

        self.speed = 18

        self.start_time = time.time()

        self.health_width = 1280
        self.max_hp = 1280
        self.hp = 1280

        self.living = True

        self.player = player 

        self.thrusting = False

        self.entering_battle = True

        self.phase_2 = False

    def battle_enterence(self):
        
        if self.entering_battle:

            self.rect.x -= 20

            if self.rect.x <=1250:

                self.rect.x = 1250  

                self.entering_battle = False 
            

    def movement(self):
        
        if self.living and self.player.living and self.phase_2 == False:

            if self.thrusting == False:

                if self.player.rect.y < (self.rect.center[1] - 75):

                    self.rect.y -= self.speed

                if self.player.rect.y > (self.rect.center[1] - 75):

                    self.rect.y += self.speed

        if not self.living:

            self.rect.y +=20

            if self.rect.y >=1600:


                self.kill()
                
    def second_phase(self):

        if self.living and self.player.living and self.phase_2 == True:

            if self.thrusting == False:

                self.rect.y += self.speed


                if self.rect.centery >= screen_height:

                    self.speed *= -1  


                if self.rect.centery <= 0:

                    self.speed *= -1
                    self.rect.y += self.speed






        if not self.living:

            self.rect.y +=20

            if self.rect.y >=1600:


                self.kill()


    def thrust_attack (self):
        
        if self.entering_battle == False:

            self.thrusting = True

            self.speed = 30

            if self.living and self.player.living:

                if abs((self.rect.center[1] - 75) - self.player.rect.y) <= self.speed:

                    self.rect.x -= self.speed

                if self.rect.x <= self.player.rect.right:

                    self.thrusting = False

                    self.rect.x += 12

                if self.rect.x >=1250:

                    self.rect.x = 1250  


    def health_bar(self):

        health_ratio = self.hp / self.max_hp

        if health_ratio >= 0:

            pygame.draw.rect(screen, dark_red_color, (165, 23, self.health_width * health_ratio, 25))          

        if health_ratio < 0:

            self.living = False

    def draw(self):

        self.health_bar()

        screen.blit(self.image,self.rect)

        if self.living:

            screen.blit(empty_progress_bar,(100,-40))  
        

