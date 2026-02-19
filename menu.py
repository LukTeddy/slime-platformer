import pygame, sys


class Menu:
    def __init__(self, screen, levels_unlocked):
        # Variables
        self.screen = screen
        self.sc_width, self.sc_height = self.screen.get_size()
        self.variable = 150
        self.m_menu = True
        self.lvl_menu = False
        self.skn_menu = False
        self.skins = ['Green', 'Red', 'Yellow', 'Dark Blue', 'Sakura', 'Magenta', 'Orange', 'HorroR', 'HorroR2', 'Rainbow', 'Rainbow2']
        self.width_skins = 105
        self.height_skins = 105
        self.levels_unlocked = levels_unlocked

        # Load Images
        self.test_font = pygame.font.Font("Sprites/Menu/Text/Sudegnakno.otf", 150)
        self.title = self.test_font.render("Slime Game", False, "Green")
        self.title_rect = self.title.get_rect(center=(self.sc_width / 2, self.variable / 1.5))

        self.start_img = pygame.image.load('Sprites/Menu/Start.png').convert_alpha()
        self.start_img = pygame.transform.scale(self.start_img, (220, 120))
        self.start_img_rect = self.start_img.get_rect(center=(self.sc_width / 2, self.sc_height / 2))

        self.levels_img = pygame.image.load('Sprites/Menu/Levels.png').convert_alpha()
        self.levels_img = pygame.transform.scale(self.levels_img, (180, 100))
        self.levels_img_rect = self.levels_img.get_rect(
            center=((self.sc_width / 2) - self.variable, self.sc_height - (self.variable / 1.5)))

        self.skins_img = pygame.image.load('Sprites/Menu/Skins.png').convert_alpha()
        self.skins_img = pygame.transform.scale(self.skins_img, (180, 100))
        self.skins_img_rect = self.skins_img.get_rect(
            center=((self.sc_width / 2) + self.variable, self.sc_height - (self.variable / 1.5)))

        self.back_img = pygame.image.load('Sprites/Menu/Back.png').convert_alpha()
        self.back_img = pygame.transform.scale(self.back_img, (100, 60))
        self.back_img_rect = self.back_img.get_rect(bottomleft=(0, self.sc_height))

        self.exit_img = pygame.image.load('Sprites/Menu/Exit.png').convert_alpha()
        self.exit_img = pygame.transform.scale(self.exit_img, (100, 60))
        self.exit_img_rect = self.exit_img.get_rect(bottomright=(self.sc_width, self.sc_height))

    def main_menu(self):
        # Draw Buttons
        self.screen.blit(self.title, self.title_rect)
        self.screen.blit(pygame.transform.scale(self.start_img, (self.start_img_rect.width, self.start_img_rect.height))
                         , self.start_img_rect)
        self.screen.blit(pygame.transform.scale(self.levels_img, (self.levels_img_rect.width,
                                                                  self.levels_img_rect.height)), self.levels_img_rect)
        self.screen.blit(pygame.transform.scale(self.skins_img, (self.skins_img_rect.width,
                                                                 self.skins_img_rect.height)), self.skins_img_rect)
        self.screen.blit(pygame.transform.scale(self.exit_img, (self.exit_img_rect.width,
                                                                self.exit_img_rect.height)), self.exit_img_rect)
        pos = pygame.mouse.get_pos()

        # Button Collisions
        if self.start_img_rect.collidepoint(pos):
            width, height = 215, 115
            self.start_img_rect = pygame.Rect((self.sc_width / 2 - width / 2, self.sc_height / 2 - height / 2),
                                              (width, height))
            if pygame.mouse.get_pressed()[0] == 1:
                self.m_menu = False
        else:
            width, height = 220, 120
            self.start_img_rect = pygame.Rect((self.sc_width / 2 - width / 2, self.sc_height / 2 - height / 2),
                                              (width, height))
        if self.levels_img_rect.collidepoint(pos):
            width, height = 175, 95
            self.levels_img_rect = pygame.Rect(
                (self.sc_width / 2 - self.variable - width / 2, self.sc_height - (self.variable / 1.5) - height / 2),
                (width, height))
            if pygame.mouse.get_pressed()[0] == 1:
                self.lvl_menu = True
                self.m_menu = False
        else:
            width, height = 180, 100
            self.levels_img_rect = pygame.Rect((self.sc_width / 2 - self.variable - width / 2, self.sc_height -
                                                (self.variable / 1.5) - height / 2), (width, height))
        if self.skins_img_rect.collidepoint(pos):
            width, height = 175, 95
            self.skins_img_rect = pygame.Rect(
                ((self.sc_width / 2) + self.variable - width / 2, self.sc_height - (self.variable / 1.5) - height / 2),
                (width, height))
            if pygame.mouse.get_pressed()[0] == 1:
                self.skn_menu = True
                self.m_menu = False
        else:
            width, height = 180, 100
            self.skins_img_rect = pygame.Rect(
                ((self.sc_width / 2) + self.variable - width / 2, self.sc_height - (self.variable / 1.5) - height / 2),
                (width, height))
        if self.exit_img_rect.collidepoint(pos):
            width, height = 95, 55
            self.exit_img_rect = pygame.Rect(
                (self.sc_width - width, self.sc_height - height),
                (width, height))
            if pygame.mouse.get_pressed()[0] == 1:
                pygame.quit()
                sys.exit()
        else:
            width, height = 100, 60
            self.exit_img_rect = pygame.Rect(
                (self.sc_width - width, self.sc_height - height),
                (width, height))

    def level_menu(self):
        self.title_level = self.test_font.render("Level Selection", False, "Green")
        self.title_level_rect = self.title_level.get_rect(center=(self.sc_width / 1.9, self.variable / 1.5))
        self.screen.blit(self.title_level, self.title_level_rect)
        self.screen.blit(pygame.transform.scale(self.back_img, (self.back_img_rect.width,
                                                                self.back_img_rect.height)), self.back_img_rect)
        self.screen.blit(pygame.transform.scale(self.exit_img, (self.exit_img_rect.width,
                                                                self.exit_img_rect.height)), self.exit_img_rect)

        # Variables
        pos = pygame.mouse.get_pos()
        row = 0
        column = 0
        # Getting The Levels
        for i in range(len(self.levels_unlocked)):
            if self.levels_unlocked[i] == True:
                width = 80
                height = 75
                self.img = pygame.image.load('Sprites/Menu/Level_Menu/' + str(i+1) + '.png').convert_alpha()
                self.img = pygame.transform.scale(self.img, (width, height))
                self.img_rect = self.img.get_rect(center=((width * row) + 200, (height * column) + 230))
                self.screen.blit(self.img, self.img_rect)
                if self.img_rect.collidepoint(pos):
                    width, height = 85, 80
                    self.img_rect = self.img.get_rect(center=((width * row) + 200, (height * column) + 230))
                    self.screen.blit(self.img, self.img_rect)
                    if pygame.mouse.get_pressed()[0] == 1:
                        level_value = i+1
                        print(level_value)
            else:
                self.lock = pygame.image.load('Sprites/Menu/Level_Menu/L.png').convert_alpha()
                self.lock = pygame.transform.scale(self.lock, (80, 75))
                self.locked_rect = self.lock.get_rect(center=((80 * row) + 200, (75 * column) + 230))
                self.screen.blit(self.lock, self.locked_rect)
            row += 1
            if row == 9:
                column += 1
                row = 0
        if self.back_img_rect.collidepoint(pos):
            width, height = 95, 55
            self.back_img_rect = pygame.Rect(
                (0, self.sc_height - height),
                (width, height))
            if pygame.mouse.get_pressed()[0] == 1:
                self.lvl_menu = False
                self.m_menu = True
        else:
            width, height = 100, 60
            self.back_img_rect = pygame.Rect(
                (0, self.sc_height - height),
                (width, height))
        if self.exit_img_rect.collidepoint(pos):
            width, height = 95, 55
            self.exit_img_rect = pygame.Rect(
                (self.sc_width - width, self.sc_height - height),
                (width, height))
            if pygame.mouse.get_pressed()[0] == 1:
                pygame.quit()
                sys.exit()
        else:
            width, height = 100, 60
            self.exit_img_rect = pygame.Rect(
                (self.sc_width - width, self.sc_height - height),
                (width, height))
        try:
            return level_value
        except UnboundLocalError:
            return False

    def player_menu(self):
        self.title = self.test_font.render("Player Selection", False, "Green")
        self.title_rect = self.title.get_rect(center=(self.sc_width / 2, self.variable / 1.5))
        self.screen.blit(self.title, self.title_rect)

    def skin_menu(self, colour) -> str:
        self.title_skin = self.test_font.render("Skin Selection", False, "Green")
        self.title_skin_rect = self.title_skin.get_rect(center=(self.sc_width / 2, self.variable / 1.5))
        self.screen.blit(self.title_skin, self.title_skin_rect)
        # Colour Text
        try:
            self.skin_equipped = self.test_font.render(colour, False, colour)
        except ValueError:
            if colour == 'Dark Blue':
                self.skin_equipped = self.test_font.render('Dark Blue', False, "Blue")
            elif colour == 'Sakura':
                self.skin_equipped = self.test_font.render(colour, False, (255, 196, 202))
            elif colour == 'HorroR' or colour == 'HorroR2':
                self.skin_equipped = self.test_font.render(':)', False, (153, 0, 0))
            elif colour == 'Rainbow' or colour == 'Rainbow2':
                self.skin_equipped = self.test_font.render('Rainbow', False, (255, 255, 255))
            else:
                print("Unknown Colour")
        self.skin_equipped_rect = self.skin_equipped.get_rect(center=
                                                              (self.sc_width / 2, self.sc_height - self.variable / 2))
        self.screen.blit(self.skin_equipped, self.skin_equipped_rect)
        self.screen.blit(pygame.transform.scale(self.back_img, (self.back_img_rect.width,
                                                                self.back_img_rect.height)), self.back_img_rect)
        self.screen.blit(pygame.transform.scale(self.exit_img, (self.exit_img_rect.width,
                                                                self.exit_img_rect.height)), self.exit_img_rect)
        # Skins Setup
        pos = pygame.mouse.get_pos()
        row = 0
        column = 0
        # Skins Run
        for i, v in enumerate(self.skins):
            self.v = pygame.image.load('Sprites/Menu/Skins/' + v + '.png')
            self.v = pygame.transform.scale(self.v, (self.width_skins, self.height_skins))
            self.v_rect = self.v.get_rect(center=(self.width_skins * row + (row * 20) + 200,
                                                  self.width_skins * column + 230))
            # Skin Selection
            if self.v_rect.collidepoint(pos):
                self.width_skins, self.height_skins = 100, 100
                self.v = pygame.transform.scale(self.v, (self.width_skins, self.height_skins))
                self.v_rect = self.v.get_rect(center=(self.width_skins * row + (row * 20) + 200,
                                                      self.width_skins * column + 230))
                if pygame.mouse.get_pressed()[0] == 1:
                    colour = v
            else:
                self.width_skins, self.height_skins = 101, 105
                self.v = pygame.transform.scale(self.v, (self.width_skins, self.height_skins))
                self.v_rect = self.v.get_rect(center=(self.width_skins * row + (row * 20) + 200,
                                                      self.width_skins * column + 230))
            self.screen.blit(pygame.transform.scale(self.v, (self.v_rect.width, self.v_rect.height)), self.v_rect)
            row += 1
            if row == round(len(self.skins)/2):
                column += 1
                row = 0
        if self.back_img_rect.collidepoint(pos):
            width, height = 95, 55
            self.back_img_rect = pygame.Rect(
                (0, self.sc_height - height),
                (width, height))
            if pygame.mouse.get_pressed()[0] == 1:
                self.skn_menu = False
                self.m_menu = True
        else:
            width, height = 100, 60
            self.back_img_rect = pygame.Rect(
                (0, self.sc_height - height),
                (width, height))
        if self.exit_img_rect.collidepoint(pos):
            width, height = 95, 55
            self.exit_img_rect = pygame.Rect(
                (self.sc_width - width, self.sc_height - height),
                (width, height))
            if pygame.mouse.get_pressed()[0] == 1:
                pygame.quit()
                sys.exit()
        else:
            width, height = 100, 60
            self.exit_img_rect = pygame.Rect(
                (self.sc_width - width, self.sc_height - height),
                (width, height))
        return colour
