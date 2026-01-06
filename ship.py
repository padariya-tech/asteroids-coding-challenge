import math
import pygame

class Ship:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = 0

        self.vx = 0
        self.vy = 0

        self.acc = 0.2
        self.friction = 0.99
        self.rot_speed = 4

    def rotate(self, direction):
        self.angle += direction * self.rot_speed

    def thrust(self):
        rad = math.radians(self.angle)
        self.vx += math.cos(rad) * self.acc
        self.vy -= math.sin(rad) * self.acc

    def update(self, w, h):
        self.x += self.vx
        self.y += self.vy

        self.vx *= self.friction
        self.vy *= self.friction

        if self.x > w: self.x = 0
        if self.x < 0: self.x = w
        if self.y > h: self.y = 0
        if self.y < 0: self.y = h

    def draw(self, screen):
        rad = math.radians(self.angle)
        points = [(15,0),(-10,-10),(-10,10)]
        rotated = []
        for x, y in points:
            rx = x*math.cos(rad) - y*math.sin(rad)
            ry = x*math.sin(rad) + y*math.cos(rad)
            rotated.append((self.x + rx, self.y - ry))
        pygame.draw.polygon(screen, (255,255,255), rotated)
