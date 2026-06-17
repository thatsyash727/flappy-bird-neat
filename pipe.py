import pygame
import random


class Pipe:
    def __init__(self, x):
        self.x = x
        self.width = 70
        self.gap_top = random.randint(60, 400)
        self.gap = 120
        self.speed = 3
        self.passed = False

    def update(self):
        self.x = self.x - self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, (78, 176, 60), (self.x, 0, self.width, self.gap_top))
        pygame.draw.rect(screen, (78, 176, 60), (self.x, self.gap_top + self.gap, self.width, 640))

    def get_rects(self):
        top_rect = pygame.Rect(self.x, 0, self.width, self.gap_top)
        bottom_rect = pygame.Rect(self.x, self.gap_top + self.gap, self.width, 640)
        return top_rect, bottom_rect