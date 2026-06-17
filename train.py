import pygame
import neat
import sys
import os
import random
from bird import Bird
from pipe import Pipe
import matplotlib.pyplot as plt

pygame.init()
screen = pygame.display.set_mode((480, 640))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 32)

generation = 0
FAST_FORWARD = False


def eval_genomes(genomes, config):
    global generation
    generation += 1
    random.seed(0)

    nets = []
    birds = []
    ge = []

    for genome_id, genome in genomes:
        net = neat.nn.FeedForwardNetwork.create(genome, config)
        nets.append(net)
        birds.append(Bird(100, 300))
        genome.fitness = 0
        ge.append(genome)

    pipes = [Pipe(480)]
    score = 0

    running = True
    while running and len(birds) > 0:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_f:
                    global FAST_FORWARD
                    FAST_FORWARD = not FAST_FORWARD    

        next_pipe = pipes[0]
        for pipe in pipes:
            if pipe.x + pipe.width > 100:
                next_pipe = pipe
                break

        # --- Each bird decides: flap or not ---
        for i in range(len(birds)):
            bird = birds[i]
            bird.update()
            ge[i].fitness += 0.1

            output = nets[i].activate((
                bird.y,
                bird.velocity,
                next_pipe.x - bird.x,
                next_pipe.gap_top,
                next_pipe.gap_top + next_pipe.gap
            ))

            if output[0] > 0.5:
                bird.flap()

        # --- Pipe collision ---
        for pipe in pipes:
            pipe.update()
            top_rect, bottom_rect = pipe.get_rects()

            for i in range(len(birds) - 1, -1, -1):
                bird = birds[i]
                bird_rect = pygame.Rect(bird.x, bird.y, 34, 24)

                if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
                    ge[i].fitness -= 1
                    birds.pop(i)
                    nets.pop(i)
                    ge.pop(i)

        # --- Floor / ceiling death ---
        for i in range(len(birds) - 1, -1, -1):
            if birds[i].y > 640 or birds[i].y < 0:
                ge[i].fitness -= 1
                birds.pop(i)
                nets.pop(i)
                ge.pop(i)

        # --- Spawn new pipe + remove off-screen + scoring ---
        add_pipe = False
        for pipe in pipes:
            if not pipe.passed and pipe.x + pipe.width < 100:
                pipe.passed = True
                add_pipe = True

        if add_pipe:
            score += 1
            for g in ge:
                g.fitness += 5
            pipes.append(Pipe(480))

        pipes = [p for p in pipes if p.x + p.width > 0]

        # --- Draw everything ---
        screen.fill((112, 197, 206))
        for pipe in pipes:
            pipe.draw(screen)
        for bird in birds:
            bird.draw(screen)

        info = font.render(
            "Gen: " + str(generation) + "  Alive: " + str(len(birds)) + "  Score: " + str(score),
            True, (255, 255, 255)
        )
        screen.blit(info, (10, 10))

        pygame.display.flip()
        if FAST_FORWARD:
            clock.tick(0)
        else:
            clock.tick(60)


def run(config_path):
    config = neat.Config(
        neat.DefaultGenome,
        neat.DefaultReproduction,
        neat.DefaultSpeciesSet,
        neat.DefaultStagnation,
        config_path
    )

    population = neat.Population(config)
    population.add_reporter(neat.StdOutReporter(True))
    stats = neat.StatisticsReporter()
    population.add_reporter(stats)

    winner = population.run(eval_genomes, 20)
    best_fitness = stats.get_fitness_stat(max)
    mean_fitness = stats.get_fitness_mean()

    plt.plot(best_fitness, label="Best")
    plt.plot(mean_fitness, label="Average")
    plt.xlabel("Generation")
    plt.ylabel("Fitness")
    plt.title("Flappy Bird NEAT Training")
    plt.legend()
    plt.savefig("training_graph.png")
    plt.show()
    print("\nBest genome:\n", winner)


if __name__ == "__main__":
    local_dir = os.path.dirname(__file__)
    config_path = os.path.join(local_dir, "config.txt")
    run(config_path)