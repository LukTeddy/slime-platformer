import pygame
from pytmx.util_pygame import load_pygame
from bs4 import BeautifulSoup
from player import Player


class Level:
    def __init__(self, surface, filename, tile_size, height, width, level_on):
        # Create Level
        self.display_surface = surface
        self.tmx_data = load_pygame(filename)
        with open(filename, 'r') as f:
            data = f.read()
        self.height = height
        self.width = width
        self.tile_size = tile_size
        self.allsprites = pygame.sprite.Group()
        self.wallsprites = pygame.sprite.Group()
        self.portalsprites = pygame.sprite.Group()
        self.deathsprites = pygame.sprite.Group()
        self.all_players = []
        self.number_of_players = 2
        self.spawnPoints = [(1, 1), (46, 12), (2, 4), (2, 3), (1, 11), (1, 1)]
        self.spawnPointX, self.spawnPointY = self.spawnPoints[level_on][0], self.spawnPoints[level_on][1]

    def check_for_end(self):
        for num, player in enumerate(self.all_players):
            player = player.sprite
            for sprite in self.portalsprites.sprites():
                if sprite.rect.colliderect(player.rect):
                    return True

    def check_for_death(self):
        for i, player in enumerate(self.all_players):
            player_sprite = player.sprite
            for sprite in self.deathsprites.sprites():
                if sprite.rect.colliderect(player_sprite.rect):
                    player_sprite.death(self.spawnPointX, self.spawnPointY, self.tile_size)

    def horizontal_movement_collision(self):
        for i, player in enumerate(self.all_players):
            player_sprite = player.sprite
            player_sprite.rect.x += player_sprite.direction.x * player_sprite.speed
            for sprite in self.wallsprites.sprites():
                if sprite.rect.colliderect(player_sprite.rect):
                    if player_sprite.direction.x < 0:
                        player_sprite.rect.left = sprite.rect.right
                    elif player_sprite.direction.x > 0:
                        player_sprite.rect.right = sprite.rect.left

    def vertical_movement_collision(self):
        for i, player in enumerate(self.all_players):
            player_sprite = player.sprite
            player_sprite.apply_gravity()
            for sprite in self.wallsprites.sprites():
                if sprite.rect.colliderect(player_sprite.rect):
                    if player_sprite.direction.y > 0:
                        player_sprite.rect.bottom = sprite.rect.top
                        player_sprite.direction.y = 0
                        player_sprite.falling = 0
                        player_sprite.jump_height = 0
                    elif player_sprite.direction.y < 0:
                        player_sprite.rect.top = sprite.rect.bottom
                        player_sprite.direction.y = 0
                        player_sprite.on_ceiling = True
            if player_sprite.falling < 0 and player_sprite.direction.y < 0 or player_sprite.direction.y > 1:
                player_sprite.on_ground = False
            if player_sprite.on_ceiling and player_sprite.direction.y > 0:
                player_sprite.on_ceiling = False

    def load_sprites(self, colour):
        # Tile Sprites
        for i in range(0, self.width):
            for j in range(0, self.height):
                for l in range(0, 3):
                    gid = self.tmx_data.get_tile_gid(i, j, l)
                    if gid:
                        img = self.tmx_data.get_tile_image_by_gid(gid)
                        sprite = pygame.sprite.Sprite()
                        sprite.image = img
                        sprite.rect = sprite.image.get_rect()
                        sprite.rect.x = i * self.tile_size
                        sprite.rect.x = i * self.tile_size
                        sprite.rect.y = j * self.tile_size
                        self.allsprites.add(sprite)
                        if l == 0:
                            self.wallsprites.add(sprite)
                        if l == 1:
                            self.portalsprites.add(sprite)
                        if l == 2:
                            self.deathsprites.add(sprite)
        # Player
        player1 = pygame.sprite.GroupSingle()
        player2 = pygame.sprite.GroupSingle()
        x = self.spawnPointX * self.tile_size
        y = self.spawnPointY * self.tile_size
        player1_sprite = Player((x, y), colour, ["w", "a", "s", "d"])
        player2_sprite = Player((x-20, y), "Red", ["UP", "LEFT", "DOWN", "RIGHT"])
        player1.add(player1_sprite)
        player2.add(player2_sprite)
        self.all_players.append(player1)
        self.all_players.append(player2)

    def redraw(self):
        for i in range(0, self.width):
            for j in range(0, self.height):
                for l in range(0, 3):
                    gid = self.tmx_data.get_tile_gid(i, j, l)
                    if gid:
                        img = self.tmx_data.get_tile_image_by_gid(gid)
                        self.display_surface.blit(img, (i * self.tile_size, j * self.tile_size))

    def run(self, level_on):
        # Level Tiles
        self.redraw()
        # Player
        for i, player in enumerate(self.all_players):
            player.update(self.display_surface, self.spawnPointX, self.spawnPointY, self.tile_size)
            self.horizontal_movement_collision()
            self.vertical_movement_collision()
            player.draw(self.display_surface)
        self.check_for_death()
        if self.check_for_end():
            level_on += 1
        return level_on
