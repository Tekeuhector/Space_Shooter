import pygame
import random
import math
from utils import resource_path

class Enemy:
    def  __init__(self, screen_width, screen_height, player):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.size = 40
        self.speed = random.uniform(2, 4)
        self.color = (0,0,255)
        self.image = pygame.image.load(resource_path("assets/alien.png")).convert_alpha()
        self.image = pygame.transform.scale(self.image, (self.size, self.size))

        # Enemy position
        side = random.choice(["top", "bottom", "left", "right"])
        if side == "top":
            self.x = random.randint(0, screen_width-self.size)
            self.y = random.uniform(0, player.rect.y - 100)
        elif side == "bottom":
            self.x = random.randint(0, screen_width-self.size)
            self.y = random.uniform(player.rect.y + player.height + 100, screen_height-self.size)
        elif side == "left":
            self.x = random.uniform(0, player.rect.x - 100)
            self.y = random.randint(0, screen_height-self.size)
        else:
            self.x = random.uniform(player.rect.x + player.width + 100, screen_width-self.size)
            self.y = random.randint(0, screen_height-self.size)
        self.rect = self.image.get_rect(center=(self.x, self.y))

    # Enemy direction
        angle = random.uniform(0, 2 * math.pi)
        self.dx = math.cos(angle)
        self.dy = math.sin(angle)
    def move(self, player):
        dir_x = player.rect.centerx - self.x
        dir_y = player.rect.centery - self.y
        distance = math.sqrt(dir_x ** 2 + dir_y ** 2)
        if distance != 0:
            dir_x /= distance
            dir_y /= distance
        self.dx = 0.95*self.dx + 0.05*dir_x
        self.dy = 0.95*self.dy + 0.05*dir_y
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed
        self.rect.center = (int(self.x), int(self.y))
        if self.x < 0 or self.x+self.size > self.screen_width:
            self.x += self.dx * self.speed
        if self.y < 0 or self.y+self.size > self.screen_height:
            self.y += self.dy * self.speed

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)
