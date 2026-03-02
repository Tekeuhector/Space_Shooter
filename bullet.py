import pygame
import math

class Bullet:
    def __init__(self, start_x, start_y, target_x, target_y):
        self.x = start_x
        self.y = start_y
        self.radius = 5
        self.speed = 20
        self.color = (255,0,0)

        # Direction calculation
        dx = target_x - start_x
        dy = target_y - start_y
        distance = math.sqrt(dx**2 + dy**2)
        if distance == 0:
            self.dx = 0
            self.dy = 0
        else:
            self.dx = dx/distance
            self.dy = dy/distance

    def move(self):
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            self.color,
            (self.x, self.y),
            self.radius
        )

    def is_off_screen(self, width, height):
        return (
            self.x < 0 or self.x > width or
            self.y < 0 or self.y > height
        )

    def get_rect(self):
        return pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius*2,
            self.radius*2
        )
