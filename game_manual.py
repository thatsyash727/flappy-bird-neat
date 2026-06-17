import pygame
import sys
import random

pygame.init()
screen = pygame.display.set_mode((480, 640))
pygame.display.set_caption("Flappy RL")
clock = pygame.time.Clock()

bird_x = 100
bird_y = 300
bird_velocity = 0
gravity = 0.5
flap_strength = -8

pipe_x = 480
pipe_width = 70
pipe_gap_top = 250
pipe_gap = 160
pipe_speed = 3
score = 0
pipe_passed = False

font = pygame.font.SysFont("Arial", 32)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_velocity = flap_strength

    screen.fill((112, 197, 206))

    bird_velocity = bird_velocity + gravity
    bird_y = bird_y + bird_velocity

    if bird_y < 0:
        bird_y = 0
        bird_velocity = 0
    if bird_y > 640 - 24:
        bird_y = 640 - 24
        bird_velocity = 0

    pipe_x = pipe_x - pipe_speed

    if pipe_x < -pipe_width:
        pipe_x = 480
        pipe_gap_top = random.randint(60, 400)
        pipe_passed = False

    bird_rect = pygame.Rect(bird_x, bird_y, 34, 24)
    top_pipe_rect = pygame.Rect(pipe_x, 0, pipe_width, pipe_gap_top)
    bottom_pipe_rect = pygame.Rect(pipe_x, pipe_gap_top + pipe_gap, pipe_width, 640)

    if bird_rect.colliderect(top_pipe_rect) or bird_rect.colliderect(bottom_pipe_rect):
        bird_y = 300
        bird_velocity = 0
        pipe_x = 480
        pipe_gap_top = random.randint(60, 400)
        score = 0
        pipe_speed = 3
        pipe_gap = 160
        pipe_passed = False

    if pipe_x + pipe_width < bird_x and not pipe_passed:
        score = score + 1
        pipe_speed = pipe_speed + 0.2
        pipe_gap = pipe_gap - 3
        if pipe_gap < 100:
            pipe_gap = 100
        pipe_passed = True
        print(score)

    pygame.draw.rect(screen, (255, 220, 50), (bird_x, bird_y, 34, 24))

    pygame.draw.rect(screen, (78, 176, 60), (pipe_x, 0, pipe_width, pipe_gap_top))
    pygame.draw.rect(screen, (78, 176, 60), (pipe_x, pipe_gap_top + pipe_gap, pipe_width, 640))

    score_text = font.render("Score: " + str(score), True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)