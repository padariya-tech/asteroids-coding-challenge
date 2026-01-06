import pygame, sys, random, math
from ship import Ship
from bullet import Bullet
from asteroid import Asteroid

pygame.init()
W,H = 800,600
screen = pygame.display.set_mode((W,H))
clock = pygame.time.Clock()

ship = Ship(W//2, H//2)
bullets = []
asteroids = [Asteroid(random.randint(0,W),random.randint(0,H))
             for _ in range(5)]

running = True
while running:
    clock.tick(60)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
            bullets.append(Bullet(ship.x, ship.y, ship.angle))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: ship.rotate(1)
    if keys[pygame.K_RIGHT]: ship.rotate(-1)
    if keys[pygame.K_UP]: ship.thrust()

    ship.update(W,H)

    for b in bullets[:]:
        b.update()
        if b.life <= 0:
            bullets.remove(b)

    for a in asteroids:
        a.update(W,H)

    for b in bullets[:]:
        for a in asteroids[:]:
            if math.hypot(b.x-a.x, b.y-a.y) < a.radius:
                bullets.remove(b)
                asteroids.remove(a)
                asteroids.extend(a.split())
                break

    screen.fill((0,0,0))
    ship.draw(screen)
    for b in bullets: b.draw(screen)
    for a in asteroids: a.draw(screen)
    pygame.display.flip()

pygame.quit()
sys.exit()
