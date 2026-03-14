import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pretty Particle Playground")

clock = pygame.time.Clock()

particles = []

class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(2, 7)

        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed

        self.life = random.randint(50, 90)
        self.max_life = self.life

        self.size = random.randint(3, 6)

        # prettier colors
        self.color = (
            random.randint(180,255),
            random.randint(120,255),
            random.randint(200,255)
        )

    def update(self):
        self.x += self.vx
        self.y += self.vy

        # gravity
        self.vy += 0.1

        # small air resistance
        self.vx *= 0.99
        self.vy *= 0.99

        self.life -= 1

    def draw(self, surf):

        fade = self.life / self.max_life
        alpha = int(255 * fade)

        glow_size = self.size * 4

        glow = pygame.Surface((glow_size*2, glow_size*2), pygame.SRCALPHA)

        pygame.draw.circle(
            glow,
            (*self.color, int(alpha*0.25)),
            (glow_size, glow_size),
            glow_size
        )

        surf.blit(glow, (self.x-glow_size, self.y-glow_size))

        particle = pygame.Surface((self.size*2, self.size*2), pygame.SRCALPHA)

        pygame.draw.circle(
            particle,
            (*self.color, alpha),
            (self.size, self.size),
            self.size
        )

        surf.blit(particle, (self.x-self.size, self.y-self.size))

    def alive(self):
        return self.life > 0


def draw_background(surface, t):
    for y in range(HEIGHT):
        r = int(30 + 20 * math.sin(y * 0.01 + t))
        g = int(60 + 40 * math.sin(y * 0.008 + t))
        b = int(120 + 40 * math.sin(y * 0.012 + t))

        pygame.draw.line(surface, (r, g, b), (0, y), (WIDTH, y))


running = True
time = 0

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    mouse = pygame.mouse.get_pos()
    buttons = pygame.mouse.get_pressed()

    if buttons[0]:
        for _ in range(12):
            particles.append(Particle(mouse[0], mouse[1]))

    time += 0.02

    draw_background(screen, time)

    for p in particles:
        p.update()

    for p in particles:
        p.draw(screen)

    particles = [p for p in particles if p.alive()]

    pygame.display.flip()
    clock.tick(60)

pygame.quit()