import pygame
import random
import time
from image_loading import *
from mechanics import scrolling_background, Player, DisplayedText,ScrollingPlanets,ProgressBar,PlayerBulletDefault,PlayerHealthBar,PlayerGasBar, Asteroids, PowerUpIcon, TriBulletPickUp,Fuel,HealthKit
from boss_fights import BossDefaultBullet, BossBird1, Boss1EggBullet
from large_events import BlackHole

pygame.init()

screen = pygame. display.set_mode((1600,800))
clock = pygame.time.Clock()
time_value = (time.time())
screen_width = screen.get_width()
screen_height = screen.get_height()

scroll = 0

gas_text = DisplayedText("Gas", 0,740,65,white_color,False,0)
health_text = DisplayedText("Health", 400, 740,65,white_color, False,0)
level_text = DisplayedText("LV",0,10,45,white_color,False,0)
reloading_text = DisplayedText("RELOADING", 1100, 740, 65, white_color,False, 0)

warning_boss_warning_text = DisplayedText("WARNING",(screen_width//2) - 400,75,200,white_color,True,0)
warning_boss_text = DisplayedText("BOSS",540,280,200,white_color,True,0)

warning_boss_warning_text.rect.centerx = screen_width // 2
warning_boss_text.rect.centerx = screen_width // 2

warning_asteroid_belt_warning_text = DisplayedText("WARNING", 0, 75, 200, white_color, True, 0)
warning_asteroid_text = DisplayedText("ASTEROID", 0, 225, 200, white_color, True, 0)
warning_belt_text = DisplayedText("BELT", 0, 375, 200, white_color, True, 0)

warning_asteroid_belt_warning_text.rect.centerx = screen_width // 2
warning_asteroid_text.rect.centerx = screen_width // 2
warning_belt_text.rect.centerx = screen_width // 2

asteroid_spawn_rate_min = 500
asteroid_spawn_rate_max = 1000

asteroid_belt_spawn_min = 300
asteroid_belt_spawn_max = 800

scrolling_planets_group = pygame.sprite.Group()
planets = ScrollingPlanets(1600)
scrolling_planets_group.add(planets)

boss_bullet_spawn_rate_min = 600
boss_bullet_spawn_rate_max = 800

progress = ProgressBar()

robin = Player(0,400)

player_health = PlayerHealthBar()

player_gas = PlayerGasBar()

power_up_icon = PowerUpIcon()

default_bullet = PlayerBulletDefault(155,475, False,0)

tri_bullet_pickup_item = TriBulletPickUp(screen_width,random.randint(0,700))

boss_1 = BossBird1(robin)

boss_bullet = BossDefaultBullet(1600,300,20)

#blackhole = BlackHole(center=(400, 400),layers=[(black_hole_layer_1_png, False),(black_hole_layer_2_png, True),(black_hole_layer_3_png, False),(black_hole_layer_4_png, True),])
black_hole = BlackHole()

'''
x1 = BlackHole(black_hole_layer_1_png, False)
x2 = BlackHole(black_hole_layer_2_png,True)
x3 = BlackHole(black_hole_layer_3_png,False)
x4 = BlackHole(black_hole_layer_4_png, True)


'''

scrolling_planets_spawner = pygame.USEREVENT + 0
pygame.time.set_timer(scrolling_planets_spawner, 15000)

asteroid_spawner = pygame.USEREVENT + 1
pygame.time.set_timer(asteroid_spawner, random.randint(asteroid_spawn_rate_min,asteroid_spawn_rate_max))

end_bullet_cooldown = pygame.USEREVENT + 2

special_bullet_timer = pygame.USEREVENT + 3

gas_depletion = pygame.USEREVENT + 4
pygame.time.set_timer(gas_depletion, 500)

reloading_text_event = pygame.USEREVENT + 5

tri_bullet_pickup_item_spawner = pygame.USEREVENT + 6
pygame.time.set_timer(tri_bullet_pickup_item_spawner, random.randint(10000, 15000))

fuel_tank_spawner = pygame.USEREVENT + 7
pygame.time.set_timer(fuel_tank_spawner,  15000)

health_kit_spawner = pygame.USEREVENT + 8
pygame.time.set_timer(health_kit_spawner, random.randint(10000, 15000))

boss_bullet_spawner = pygame.USEREVENT + 9
pygame.time.set_timer(boss_bullet_spawner,random.randint(boss_bullet_spawn_rate_min,boss_bullet_spawn_rate_max))

asteroid_belt_spawner = pygame.USEREVENT + 10
pygame.time.set_timer(asteroid_belt_spawner, random.randint(asteroid_belt_spawn_min,asteroid_belt_spawn_max))


player_group = pygame.sprite.Group()
player_group.add(robin)

player_bullet_group = pygame.sprite.Group()

boss_bullet_group = pygame.sprite.Group()
boss_bullet_group.add(boss_bullet)

asteroid_group = pygame.sprite.Group()
asteroids_rocks = Asteroids(1600,random.randint(0,700))
asteroid_group.add(asteroids_rocks)

fuel_tank_group = pygame.sprite.Group()
fuel_tank = Fuel(1600,random.randint(0,600))
fuel_tank_group.add(fuel_tank)

health_kit_group = pygame.sprite.Group()
health_kit_box = HealthKit(1600,random.randint(0,650))
health_kit_group.add(health_kit_box)

tri_bullet_pickup_group = pygame.sprite.Group()
tri_bullet_pickup_group.add(tri_bullet_pickup_item)

can_shoot = True

tri_bullet_enabled = False

power_up_start_time = 0
power_up_duration = 10000

tri_bullet_start_time = pygame.time.get_ticks()

in_boss_fight = False


run = True

while run:

    #print(pygame.mouse.get_pos())

    if tri_bullet_enabled:

        if pygame.time.get_ticks() - tri_bullet_start_time >= power_up_duration:

            tri_bullet_enabled = False 


    events = pygame.event.get() 

    for event in events:

        if event.type == scrolling_planets_spawner:

            planets = ScrollingPlanets(1600)
            scrolling_planets_group.add(planets)    

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and can_shoot and tri_bullet_enabled and event.key:

                bullet_1_straight = PlayerBulletDefault(robin.rect.x + 200, robin.rect.y + 80, False,0)
                bullet_2_angled = PlayerBulletDefault(robin.rect.x + 200, robin.rect.y + 80, True,-30)
                bullet_3_angled = PlayerBulletDefault(robin.rect.x + 200, robin.rect.y + 80, True,30)

                player_bullet_group.add(bullet_2_angled,bullet_3_angled,bullet_1_straight)

                can_shoot = False       

                pygame.time.set_timer(end_bullet_cooldown, 800, loops=1)

            if event.key == pygame.K_SPACE and can_shoot:

                default_bullet = PlayerBulletDefault(robin.rect.x + 200, robin.rect.y + 80, False,0)

                player_bullet_group.add(default_bullet)

                can_shoot = False 

                pygame.time.set_timer(end_bullet_cooldown, 400, loops=1)

        if event.type == end_bullet_cooldown:

            can_shoot = True 

        if event.type == asteroid_spawner and in_boss_fight == False:

            space_rocks = Asteroids(1600,random.randint(0,600))
            asteroid_group.add(space_rocks)

        if event.type == gas_depletion:

            player_gas.gas -= 3
            player_gas.display()

        if event.type == fuel_tank_spawner:

            fuel_tank = Fuel(1600,random.randint(0,650))
            fuel_tank_group.add(fuel_tank)

        if event.type == health_kit_spawner:
        
            health_kit_box = HealthKit(1600,random.randint(0,650))

            health_kit_group.add(health_kit_box)     

        if event.type == tri_bullet_pickup_item_spawner:

            tri_bullet_pickup_item = TriBulletPickUp(screen_width, random.randint(0, 650))

            tri_bullet_pickup_group.add(tri_bullet_pickup_item)
    
        if event.type == boss_bullet_spawner and in_boss_fight and boss_1.living:


            bullet_speed = 20

            if boss_1.hp > boss_1.max_hp // 2:

                boss_bullet_shooting = BossDefaultBullet(boss_1.rect.x, boss_1.rect.center[1]+30, bullet_speed)

                boss_bullet_group.add(boss_bullet_shooting)

            else:  

                if boss_1.phase_2 == True:

                    boss_bullet_spawn_rate_min = 400
                    boss_bullet_spawn_rate_max = 600

                    pygame.time.set_timer(boss_bullet_spawner,random.randint(boss_bullet_spawn_rate_min, boss_bullet_spawn_rate_max))                    

                boss_bullet_egg_shooting = Boss1EggBullet(boss_1.rect.x, boss_1.rect.center[1]+30, False, 0)
              

                Boss1EggBullet.egg_bullet_shot +=1

                if Boss1EggBullet.egg_bullet_shot > 5:

                    Boss1EggBullet.egg_bullet_shot = 0


                    boss_bullet_egg_angled_up = Boss1EggBullet(boss_1.rect.x, boss_1.rect.center[1]+30, True, 300)
                    boss_bullet_egg_angled_down = Boss1EggBullet(boss_1.rect.x, boss_1.rect.center[1]+30, True, 240)                      



                    boss_bullet_group.add(boss_bullet_egg_angled_up,boss_bullet_egg_angled_down)
                    

                boss_bullet_group.add(boss_bullet_egg_shooting)

                #print(Boss1EggBullet.egg_bullet_shot)



        if event.type == asteroid_belt_spawner and progress.level >= 10 and progress.level < 15:

            space_rocks = Asteroids(1600,random.randint(0,600))
            asteroid_group.add(space_rocks)

        if player_health.hp <= 0 or player_gas.gas <= 0:

            robin.living = False

        else:

            robin.living = True


        if event.type == pygame.QUIT: 
            run = False


    collided_asteroids = pygame.sprite.spritecollide(robin, asteroid_group, False, pygame.sprite.collide_mask)

    for asteroid in collided_asteroids:

        if not asteroid.exploding and asteroid not in currently_exploding_asteroids:  

            asteroid.start_explosion()

            player_health.hp -= 50

    currently_exploding_asteroids = set()

    bullet_hits = pygame.sprite.groupcollide(player_bullet_group, asteroid_group, True, False, pygame.sprite.collide_mask)

    for bullet, asteroids_hit in bullet_hits.items():

        for asteroid in asteroids_hit:

            if not asteroid.exploding:

                asteroid.start_explosion()

                currently_exploding_asteroids.add(asteroid)
            
    if pygame.sprite.spritecollide(robin, fuel_tank_group, True, pygame.sprite.collide_mask):

        player_gas.gas += 60

    if pygame.sprite.spritecollide(robin, health_kit_group, True, pygame.sprite.collide_mask):

        player_health.hp += 100

    if pygame.sprite.spritecollide(robin, tri_bullet_pickup_group, True, pygame.sprite.collide_mask):

        tri_bullet_enabled = True

        tri_bullet_start_time = pygame.time.get_ticks() 

    if  pygame.sprite.spritecollide(boss_1, player_bullet_group, True, pygame.sprite.collide_mask):

        boss_1.hp -= 700

    boss_bullets_in_space = pygame.sprite.spritecollide(robin, boss_bullet_group, False, pygame.sprite.collide_mask)
        
    for bullet_shooting in boss_bullets_in_space:

        player_health.hp -= 37
        bullet_shooting.kill()
        
    
    screen.fill((255, 255, 255))

    scroll = scrolling_background(scroll)

    if in_boss_fight == False:
        
        progress.display()
        level_text.display()

    scrolling_planets_group.draw(screen)
    scrolling_planets_group.update()  

    for bullet in player_bullet_group:

        bullet.display()
        bullet.shoot()

    robin.move()
    robin.display()

    fuel_tank_group.draw(screen)
    fuel_tank_group.update()

    health_kit_group.draw(screen)
    health_kit_group.update()

    tri_bullet_pickup_group.draw(screen)
    tri_bullet_pickup_group.update()

    if progress.level == 5:

        in_boss_fight = True

        warning_boss_warning_text.flash()
        warning_boss_text.flash()

        boss_1.battle_enterence()
        boss_1.draw()        

        if robin.living:

            for boss_bullet_i in boss_bullet_group:

                boss_bullet_i.shoot()
                boss_bullet_i.display()


            if boss_1.hp > boss_1.max_hp // 2:

                boss_1.phase_2 == False
                boss_1.movement()


            if boss_1.hp <= boss_1.max_hp // 2:

                boss_1.image = boss_bird_1_angry_png

                boss_1.phase_2 = True

                boss_1.second_phase()

            if boss_1.hp < 0 and boss_1.rect.top >= 1300:

                in_boss_fight = False

                progress.reset_for_level(6)
          
    if progress.level >= 10 and progress.level < 15:

        warning_asteroid_belt_warning_text.flash()
        warning_asteroid_text.flash()
        warning_belt_text.flash()

    asteroid_group.update()

    player_health.display()
    player_gas.display()

    gas_text.display()
    health_text.display()

    #blackhole.update()
    #blackhole.draw(screen)
    #x1.display()
    #x1.turn()

    #black_hole.display()


    
    if can_shoot == False:

        
        reloading_text.display()
                
    
    if tri_bullet_enabled:

        power_up_icon.display_tri_icon()

    else:

        power_up_icon.display_default_icon()        

    #print(int(clock.get_fps()))

    pygame.display.flip()
    clock.tick(30)






