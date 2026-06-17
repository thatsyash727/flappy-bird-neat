import pygame

class Bird:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.velocity = 0
        self.alive = True
        self.gravity = 0.5
        self.flap_strength = -8

    def flap(self):
        self.velocity = self.flap_strength

    def update(self):
        self.velocity = self.velocity + self.gravity
        self.y = self.y + self.velocity

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 220, 50), (self.x, self.y, 34, 24))