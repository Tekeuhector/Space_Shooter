import pygame
from utils import resource_path

class Player:
    def __init__(self, name, screen_width, screen_height, speed=5):
        self.name = name
        self.width = 60
        self.height = 60
        self.x = 0.5*screen_width-0.5*self.width
        self.y = 0.5*screen_height-0.5*self.height
        self.speed = speed
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.image = pygame.image.load(resource_path("assets/player.png")).convert_alpha()
        self.image = pygame.transform.scale(self.image, (self.width, self.height))
        self.rect = self.image.get_rect(center=(self.x,self.y))

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def move(self, dx=0, dy=0):
        self.x += dx*self.speed
        self.y += dy * self.speed
        self.rect.center = (self.x, self.y)
        if self.x + self.width > self.screen_width :
            self.x = self.screen_width - self.width
        if self.x < 0:
            self.x = 0
        if self.y + self.height > self.screen_height :
            self.y = self.screen_height - self.height
        if self.y < 0:
            self.y = 0

    # Collisions
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
