import pygame, sys
from level import Level
from menu import Menu
from bs4 import BeautifulSoup
from database import Database

# Database Data
SQL = Database()
level_on = 1
levels_unlocked = [False for i in range(0, 27)]

# File Setup
filename = 'Sprites/Levels/level'+str(level_on)+'.tmx'
tile_size = 20
with open(filename, 'r') as f:
    data = f.read()
Bs_data = BeautifulSoup(data, 'xml')
height = int(Bs_data.map['height'])
width = int(Bs_data.map['width'])

# Pygame Setup
pygame.init()
screen = pygame.display.set_mode((width * tile_size, height * tile_size))
pygame.display.set_caption("Slime Game")
pygame.display.set_icon(pygame.image.load('Sprites/Player/Green/idle/1.png'))
clock = pygame.time.Clock()

# Variables/More Setup
menu = Menu(screen, levels_unlocked)
colour = 'Green'
run_level = True

# Loop
while True:
    screen.fill('black')
    # Main Menu
    if menu.m_menu:
        menu.main_menu()
    # Level Menu
    elif menu.lvl_menu:
        level_menu = menu.level_menu()
        if level_menu >= 1:
            level_on = level_menu
            menu.lvl_menu = False
            menu.m_menu = False
            run_level = True
    # Skin Menu
    elif menu.skn_menu:
        colour = menu.skin_menu(colour)
    # Load Level
    elif run_level:
        # Levels Unlocked
        levels_unlocked[level_on-1] = True
        # Level Initialise
        filename = 'Sprites/Levels/level' + str(level_on) + '.tmx'
        with open(filename, 'r') as f:
            data = f.read()
        Bs_data = BeautifulSoup(data, 'xml')
        level = Level(screen, filename, tile_size, height, width, level_on)
        level.load_sprites(colour)
        run_level = False
    # Run Level
    else:
        level_done = level.run(level_on)
        if level_done > level_on:
            level_on = level_done
            run_level = True
    # Check If Quit
    for event in pygame.event.get():
        keys = pygame.key.get_pressed()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                menu = Menu(screen, levels_unlocked)
                menu.m_menu = True
        if event.type == pygame.QUIT:
            # Update Database and Exit
            SQL.update_level(level_on, levels_unlocked)
            SQL.close()
            pygame.quit()
            sys.exit()
    pygame.display.update()
    clock.tick(60)
