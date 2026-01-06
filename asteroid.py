import pygame
import random

class Asteroid:
    def __init__(self, x, y, radius=30, level=3):
        self.x = x
        self.y = y
        self.radius = radius
        self.level = level
        self.vx = random.uniform(-2, 2) * (4 - level)
        self.vy = random.uniform(-2, 2) * (4 - level)

    def update(self, w, h):
        self.x += self.vx
        self.y += self.vy

        if self.x > w: self.x = 0
        if self.x < 0: self.x = w
        if self.y > h: self.y = 0
        if self.y < 0: self.y = h

    def draw(self, screen):
        pygame.draw.circle(screen, (200,200,200),
                           (int(self.x), int(self.y)),
                           self.radius, 2)

    def split(self):
        if self.level > 1:
            return [
                Asteroid(self.x, self.y,
                         self.radius//2, self.level-1),
                Asteroid(self.x, self.y,
                         self.radius//2, self.level-1)
            ]
        return []
