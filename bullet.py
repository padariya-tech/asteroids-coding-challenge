import math
import pygame

class Bullet:
    def __init__(self, x, y, angle):
        rad = math.radians(angle)
        self.x = x
        self.y = y
        self.vx = math.cos(rad) * 6
        self.vy = -math.sin(rad) * 6
        self.life = 60

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def draw(self, screen):
        pygame.draw.circle(screen, (255,255,255),
                           (int(self.x), int(self.y)), 2)
