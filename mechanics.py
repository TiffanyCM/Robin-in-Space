import pygame
import math
import random
import time
from image_loading import *


pygame.init()

small_font_size = 20

screen_width = 1600
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Robin In Space")


general_font_size = 45
general_font = pygame.font.Font("ARCADECLASSIC.ttf", general_font_size)

clock = pygame.time.Clock()

time_value = (time.time())

background_width = custom_space_background_png.get_width()

background_planets = [planet1_png,planet2_png,planet3_png,planet4_png,planet5_png,planet6_png,planet7_png,planet8_png,planet9_png,planet10_png,sun_png]

#asteroid_list = [asteroid_1_png,asteroid_2_png,asteroid_3_png]

asteroid_list = [asteroid_1_1_png, asteroid_2_1_png,asteroid_3_1_png]

asteroid_1_explode = [asteroid_1_1_png,asteroid_1_4_png,asteroid_1_5_png,asteroid_1_6_png]
asteroid_2_explode = [asteroid_2_1_png,asteroid_2_2_png,asteroid_2_3_png,asteroid_2_4_png]
asteroid_3_explode = [asteroid_3_1_png,asteroid_3_2_png,asteroid_3_3_png,asteroid_3_4_png,asteroid_3_5_png]

asteroid_explode_list = [asteroid_1_explode,asteroid_2_explode,asteroid_3_explode]

asteroid_spin_speed_list = [3,4,5]

pick_up_item_speed = 5



class DisplayedText:

    def __init__(self, text, x, y,font_size,color,flashing,flash_time):

        self.text = text
        self.font_size = font_size
        self.font = pygame.font.Font("ARCADECLASSIC.ttf", self.font_size)
        self.image = self.font.render(text, True, color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.font_size = font_size
        
        self.color = color
        self.flashing = flashing
        self.flash_time = flash_time

        self.flash_frames_start = 0

        self.start_time = time.time()

    def flash(self):


        if self.flashing == True:

            elasped_time = time.time() - self.start_time

            if elasped_time < .75:

                text_display = self.font.render(self.text, False, self.color)

                screen.blit(text_display,(self.rect.x,self.rect.y))

            if elasped_time >= .75 and elasped_time < 1:

                self.flashing == False

            if elasped_time >=1:

                self.flashing = True

                self.start_time = time.time() 

                self.flash_frames_start +=1

                if self.flash_frames_start >= 4:

                    self.flashing = False

    def display(self):

        text_display = self.font.render(self.text, False, self.color)

        
        screen.blit(text_display, (self.rect.x, self.rect.y))


def scrolling_background(scroll):
    

    tiles = math.ceil(screen_width / background_width) + 1

    for i in range (0, tiles):

        screen.blit(custom_space_background_png,(i * background_width + scroll, 0))

    scroll -= 2


    if abs(scroll) > background_width:

        scroll = 0


    return scroll


class ScrollingPlanets(pygame.sprite.Sprite):

    def __init__(self, x):

        pygame.sprite.Sprite.__init__(self)
        self.image = random.choice(background_planets)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = random.randint(0,400)

    def draw(self):

       screen.blit(self.image, (self.rect.x, self.rect.y))

    def update(self):

       self.rect.x -= 5

       if self.rect.right < 0:

           self.kill()



class ProgressBar:

    def __init__(self):

        self.image = empty_progress_bar

        self.progress_ship_image = empty_spaceship
        self.progress_ship_x_pos = 0

        self.progress_rectange_length = 0

        self.level = 1
        self.last_cycle = 0

        self.time_track = 0       # <-- keep this stored
        self.start_time = time.time()  # <-- new: track reset point        


    def reset_for_level(self, new_level):

        self.level = new_level

        self.start_time = time.time()

        self.time_track = 0

        self.progress_ship_x_pos = 150

        self.last_cycle = 0

    def keep_track(self):

        elapsed = time.time() - self.start_time

        self.time_track = (elapsed * 42.67) % 1280

        #42.67

        self.progress_ship_x_pos = self.time_track + 150

        if self.time_track < self.last_cycle:

            self.level += 1

        self.last_cycle = self.time_track


    def display(self):

        self.keep_track()

        level_text = DisplayedText("{}".format(self.level),75,10,general_font_size,white_color,False,0)

        level_text.display()

        screen.blit(self.image,(100,-40))

        pygame.draw.rect(screen,light_blue_color,(165,23,self.time_track,25))

        screen.blit(self.progress_ship_image,(self.progress_ship_x_pos,10))

        
class Player(pygame.sprite.Sprite):

    def __init__ (self, x, y):

        pygame.sprite.Sprite.__init__(self)

        self.image = pygame.transform.scale(robin_spaceship_png,(250, 200))
        self.rect = self.image.get_rect()

        self.rect.x = x
        self.rect.y = y

        self.speed = 20

        self.living = True



    def move(self):

        if self.living:

            dx = 0
            dy = 0

            #movement
            key = pygame.key.get_pressed()

            if key[pygame.K_d]:

                dx += self.speed

            if key[pygame.K_a]:

                dx -= self.speed

            if key[pygame.K_s]:

                dy += self.speed

            if key[pygame.K_w]:

                dy -= self.speed

            self.rect.x += dx       
            self.rect.y += dy

            #bounderies

            if self.rect.x < 0:

                self.rect.x = 0

            if self.rect.x > (screen_width - 250):

                self.rect.x = (screen_width - 250)

            if self.rect.y < 0:

                self.rect.y = 0

            if self.rect.y > 550:
                self.rect.y = 550

        if not self.living:

            dx = 0
            dy = 0            

            key = pygame.key.get_pressed()

            if key[pygame.K_d]:

                dx += 5

            if key[pygame.K_a]:

                dx -= 5


            self.rect.x += dx       
            self.rect.y += dy

            self.rect.y += 25


            if self.rect.top >= screen_height:

                pass 

    def display(self):

        screen.blit(self.image, (self.rect.x,self.rect.y))


class PlayerHealthBar:

    def __init__(self):

        self.x = 650
        self.y = 750
        self.width = 180
        self.height = 80
        self.hp = 300
        self.max_health = 300


    def display(self):

        ratio = self.hp / self.max_health


        if self.hp > 300:

            self.hp = 300

        '''

        if ratio > 1:

            ratio = 1

        '''    
        
        pygame.draw.rect(screen, "red", (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, "green", (self.x, self.y, self.width * ratio, self.height)) 

        #print(self.hp)           

class PlayerGasBar:

    def __init__(self):

        self.x = 135
        self.y = 750
        self.width = 180
        self.height = 80
        self.gas = 300
        self.max_gas = 300


    def display(self):

        ratio = self.gas / self.max_gas

        if ratio > 1:

            ratio = 1

        pygame.draw.rect(screen, "red", (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, "green", (self.x, self.y, self.width * ratio, self.height))     


class PowerUpIcon:

    def __init__(self):

        self.image = blank_powerup_icon_png
        self.tri_bullets_image = tri_bullet_icon_png

        self.x = 1440
        self.y = 640

    def display_default_icon(self):

        screen.blit(self.image,(self.x,self.y))

    def display_tri_icon(self):


        screen.blit(self.tri_bullets_image,(self.x,self.y))


class PlayerBulletDefault(pygame.sprite.Sprite):

    def __init__(self, x, y, angled, angle_turned):

        super().__init__()

        pygame.sprite.Sprite.__init__(self)

        self.image = player_single_bullet_png
        self.rect = self.image.get_rect()

        self.mask = pygame.mask.from_surface(self.image)

        self.angled_image_up = pygame.transform.rotate(self.image, 30)
        self.angled_image_down = pygame.transform.rotate(self.image, -30)

        self.rect.x = x
        self.rect.y = y

        self.angled = angled
        self.angled_turned = angle_turned

    def shoot(self):

        if self.angled == False:

            self.rect.x += 20  

        if self.angled == True:

            if self.angled_turned == 30:

                self.rect.x +=20
                self.rect.y -=10     

            elif self.angled_turned == -30:

                self.rect.x += 20
                self.rect.y += 10    

        if self.rect.left > 1600:
            self.kill()


    def display(self):

        if self.angled == True and self.angled_turned == 30:

            screen.blit(self.angled_image_up, (self.rect.x, self.rect.y))

        elif self.angled == True and self.angled_turned == -30:

            screen.blit(self.angled_image_down, (self.rect.x, self.rect.y))

        else:

            screen.blit(self.image, (self.rect.x, self.rect.y))

class Fuel(pygame.sprite.Sprite):

    def __init__ (self, x, y):

        pygame.sprite.Sprite.__init__(self)
        self.image = fuel_png
        self.mask = pygame.mask.from_surface(self.image)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y


    def draw(self):

        screen.blit(self.image, self.rect)

    def update(self):

        self.rect.x -= pick_up_item_speed

        if self.rect.right < 0:

            self.kill()

class HealthKit(pygame.sprite.Sprite):

    def __init__ (self, x, y):

        pygame.sprite.Sprite.__init__(self)
        self.image = health_kit_png
        self.mask = pygame.mask.from_surface(self.image)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def draw(self):

        screen.blit(self.image, self.rect)

    def update(self):

        self.rect.x -= pick_up_item_speed

        if self.rect.right < 0:

            self.kill()

class TriBulletPickUp(pygame.sprite.Sprite):

    def __init__ (self,x,y):

        pygame.sprite.Sprite.__init__(self)

        self.image = player_tri_bullet_pack_png
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)

        self.rect.x = x
        self.rect.y = y

    def draw(self):

        screen.blit(self.image, self.rect)    

    def update(self):    

        self.rect.x -= pick_up_item_speed

        if self.rect.right < 0:

            self.kill()
     
class Asteroids(pygame.sprite.Sprite):

    def __init__(self,x,y):

        pygame.sprite.Sprite.__init__(self)

        self.angle = random.randint(0,360)
        self.asteroid_selected_num = random.randint(0,2)
        self.asteroid_selected = asteroid_list[self.asteroid_selected_num]


        self.original_image = self.asteroid_selected
        self.image = self.original_image  
        self.mask = pygame.mask.from_surface(self.image)

        self.alpha_num = 255
        self.alpha = self.image.set_alpha(self.alpha_num)

        self.rect = self.image.get_rect(center = self.image.get_size())
        self.rect.x = x
        self.rect.y = y      
         
        self.exploding = False
        self.explosion_frames = asteroid_1_explode
        self.destroy_start_time = time.time()
        self.explode_speed = 10

        self.asteroid_speed_min = 20
        self.asteroid_speed_max = 30

    def turn(self):

        self.angle += 2

        if self.angle >= 360:

            self.angle = 0        

    def asteroid_pick(self):

        self.explosion_frames = asteroid_explode_list[self.asteroid_selected_num]

    def update(self):

        if self.exploding == False:


            rotated =  pygame.transform.rotate(self.image, self.angle)
            rotated_rect = rotated.get_rect(center=self.rect.center)

            screen.blit(rotated, rotated_rect)

            self.turn()

            self.rect.x -= random.randint(self.asteroid_speed_min,self.asteroid_speed_max)

            if self.rect.right < 0:

                self.kill()

        elif self.exploding == True: 

            self.asteroid_pick()           

            explode_speed = 20

            self.rect.x -= 8

            

            explode_elasped_time = int(((time.time() - self.destroy_start_time))* explode_speed)   

            if explode_elasped_time >= len(self.explosion_frames):

                self.kill()

            else: 
  
                self.alpha_num -= 15

                frame_raw = self.explosion_frames[explode_elasped_time]

                frame_rotated = pygame.transform.rotate(frame_raw,self.angle)
                frame_rotated.set_alpha(self.alpha_num)
                frame_rotated_rect = frame_rotated.get_rect(center = self.rect.center)

                screen.blit(frame_rotated, frame_rotated_rect)   

    def start_explosion(self):

        self.exploding = True

        self.destroy_start_time = time.time()



