import pygame

pygame.init()
screen = pygame.display.set_mode((1600, 800))

black_color = (0,0,0)
white_color = (255,255,255)
light_blue_color = (0,152,255)
dark_red_color = (150,0,0)


robin_spaceship_png = pygame.image.load("images/player/robin_spaceship.png")

custom_space_background_png = pygame.image.load("images\screens\custom_space_background.png")

blank_powerup_icon_png = pygame.image.load("images/buttons/blank_powerup_icon.png")
blank_powerup_icon_png = pygame.transform.scale(blank_powerup_icon_png,(175,175))

tri_bullet_icon_png = pygame.image.load("images/buttons/tri_bullet_icon.png")
tri_bullet_icon_png = pygame.transform.scale(tri_bullet_icon_png,(175,175))

empty_progress_bar = pygame.image.load("images\misc\progress_bar_blank.png")
empty_progress_bar = pygame.transform.scale(empty_progress_bar,(1400,150))

empty_spaceship = pygame.image.load("images\misc\empty_spaceship.png")
empty_spaceship = pygame.transform.scale(empty_spaceship,(100,50))

#asteroid_1_png = pygame.image.load("images/flying_space_objects/asteroid_1.png").convert_alpha()
#asteroid_2_png = pygame.image.load("images/flying_space_objects/asteroid_2.png").convert_alpha()
#asteroid_3_png = pygame.image.load("images/flying_space_objects/asteroid_3.png").convert_alpha()

asteroid_1_1_png = pygame.image.load("images/flying_space_objects/asteroid_1_1.png")
asteroid_1_2_png = pygame.image.load("images/flying_space_objects/asteroid_1_2.png")
asteroid_1_3_png = pygame.image.load("images/flying_space_objects/asteroid_1_3.png")
asteroid_1_4_png = pygame.image.load("images/flying_space_objects/asteroid_1_4.png")
asteroid_1_5_png = pygame.image.load("images/flying_space_objects/asteroid_1_5.png")
asteroid_1_6_png = pygame.image.load("images/flying_space_objects/asteroid_1_6.png")

asteroid_1_1_png = pygame.transform.scale(asteroid_1_1_png,(200,200))

asteroid_2_1_png = pygame.image.load("images/flying_space_objects/asteroid_2_1.png")
asteroid_2_2_png = pygame.image.load("images/flying_space_objects/asteroid_2_2.png")
asteroid_2_3_png = pygame.image.load("images/flying_space_objects/asteroid_2_3.png")
asteroid_2_4_png = pygame.image.load("images/flying_space_objects/asteroid_2_4.png")

asteroid_2_1_png = pygame.transform.scale(asteroid_2_1_png,(250,250))
asteroid_2_2_png = pygame.transform.scale(asteroid_2_2_png,(250,250))
asteroid_2_3_png = pygame.transform.scale(asteroid_2_3_png,(250,250))
asteroid_2_4_png = pygame.transform.scale(asteroid_2_4_png,(250,250))

asteroid_3_1_png = pygame.image.load("images/flying_space_objects/asteroid_3_1.png")
asteroid_3_2_png = pygame.image.load("images/flying_space_objects/asteroid_3_2.png")
asteroid_3_3_png = pygame.image.load("images/flying_space_objects/asteroid_3_3.png")
asteroid_3_4_png = pygame.image.load("images/flying_space_objects/asteroid_3_4.png")
asteroid_3_5_png = pygame.image.load("images/flying_space_objects/asteroid_3_5.png")

asteroid_3_1_png = pygame.transform.scale(asteroid_3_1_png,(300,300))
asteroid_3_2_png = pygame.transform.scale(asteroid_3_2_png,(300,300))
asteroid_3_3_png = pygame.transform.scale(asteroid_3_3_png,(300,300))
asteroid_3_4_png = pygame.transform.scale(asteroid_3_4_png,(300,300))
asteroid_3_5_png = pygame.transform.scale(asteroid_3_5_png,(300,300))

planet1_png = pygame.image.load("images\planets\planet1.png")
planet2_png = pygame.image.load("images\planets\planet2.png")
planet3_png = pygame.image.load("images\planets\planet3.png")
planet4_png = pygame.image.load("images\planets\planet4.png")
planet5_png = pygame.image.load("images\planets\planet5.png")
planet6_png = pygame.image.load("images\planets\planet6.png")
planet7_png = pygame.image.load("images\planets\planet7.png")
planet8_png = pygame.image.load("images\planets\planet8.png")
planet9_png = pygame.image.load("images\planets\planet9.png")
planet10_png = pygame.image.load("images\planets\planet10.png")
sun_png = pygame.image.load("images\planets\sun.png")

player_single_bullet_png = pygame.image.load("images/bullets/bullet_shot.png")
player_tri_bullet_pack_png = pygame.image.load("images/bullets/bullet_pack.png")
player_tri_bullet_pack_png = pygame.transform.scale(player_tri_bullet_pack_png,(100,100))

fuel_png = pygame.image.load("images/collectables/fuel.png")
fuel_png = pygame.transform.scale(fuel_png,(100,100))

health_kit_png = pygame.image.load("images\collectables\health_kit.png")
health_kit_png = pygame.transform.scale(health_kit_png,(100,100))

coin_png = pygame.image.load("images\collectables\coin.PNG")
coin_png = pygame.transform.scale(coin_png,(75,75))

small_enemy_ship_png = pygame.image.load("images\enemies\small_enemy_ship.png")


boss_bird_1_png = pygame.image.load("images\enemies/bird_boss_1.png")
boss_bird_1_png = pygame.transform.scale(boss_bird_1_png,(600,400))
boss_bird_1_angry_png = pygame.image.load("images/enemies/bird_boss_1_angry.png")
boss_bird_1_angry_png = pygame.transform.scale(boss_bird_1_angry_png,(600,400))

boss_bullet_png = pygame.image.load("images\enemies\enemy_bullet.png")
boss_bullet_png = pygame.transform.scale(boss_bullet_png,(50,50))

boss_bird_1_egg_bullet_png = pygame.image.load("images\enemies\crow_egg_bullet.png")
boss_bird_1_egg_bullet_png = pygame.transform.scale(boss_bird_1_egg_bullet_png,(100,100))

bird_poop_png = pygame.image.load("images/enemies/bird_poop.png")
bird_poop_png = pygame.transform.scale(bird_poop_png, (40,40))

long_boss_bullet_png = pygame.image.load("images\enemies\long_enemy_bullet.png")
long_boss_bullet_png  = pygame.transform.scale(long_boss_bullet_png,(100,50))

black_hole_layer_1_png = pygame.image.load("images/events/blackhole_layer1.png")
black_hole_layer_2_png = pygame.image.load("images/events/blackhole_layer2.png")
black_hole_layer_3_png = pygame.image.load("images/events/blackhole_layer3.png")
black_hole_layer_4_png = pygame.image.load("images/events/blackhole_layer4.png")
black_hole_png = pygame.image.load("images/events/black_hole.png")

space_cave_1_spikes = pygame.image.load("images\space_caves\space_cave_1_spikes.png")