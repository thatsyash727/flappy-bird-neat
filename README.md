# Flappy Bird with NEAT Evolution 🐦🧠

## Overview

This project implements the classic **Flappy Bird** game and trains an artificial intelligence to play it using the **NEAT (NeuroEvolution of Augmenting Topologies)** algorithm.

Instead of manually programming the bird's behavior, NEAT evolves neural networks over multiple generations, gradually improving their ability to navigate through pipes and achieve higher scores.

---

## Features

✅ Classic Flappy Bird gameplay
✅ AI learns through evolution using NEAT
✅ Dynamic neural network topology growth
✅ Fitness-based selection and reproduction
✅ Real-time visualization of training
✅ Generation and fitness tracking
✅ High-score monitoring

---

## How It Works

The AI bird receives information from the game environment, such as:

* Bird's current height
* Distance to the next pipe
* Height of the top pipe
* Height of the bottom pipe

These inputs are fed into a neural network evolved by NEAT.

The network outputs a decision:

* **Jump**
* **Do Nothing**

Over successive generations, the best-performing birds survive and reproduce, resulting in increasingly skilled gameplay.

---

## Technologies Used

* Python
* Pygame
* NEAT-Python

---

## Project Structure

```text
Flappy-Bird-NEAT/
│
├── assets/
│   ├── bird.png
│   ├── pipe.png
│   ├── base.png
│   └── bg.png
│
├── config-feedforward.txt
├── flappy_bird.py
├── visualize.py
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/flappy-bird-neat.git
cd flappy-bird-neat
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install pygame neat-python
```

---

## Running the Project

Start the training process:

```bash
python flappy_bird.py
```

The AI will begin evolving and attempting to master the game.

---

## Training Process

1. Generate an initial population of random neural networks.
2. Let each bird play Flappy Bird.
3. Assign fitness scores based on survival and progress.
4. Select the best-performing birds.
5. Create offspring through mutation and crossover.
6. Repeat for multiple generations.

Over time, the birds become significantly better at avoiding obstacles.

---

## Example Output

```text
Generation: 1
Birds Alive: 50
Best Fitness: 12

Generation: 10
Birds Alive: 50
Best Fitness: 87

Generation: 50
Birds Alive: 50
Best Fitness: 520
```

---

## Future Improvements

* Save and load trained genomes
* Visualize neural network structures
* Add difficulty scaling
* Implement parallel training
* Create leaderboard system
* Support different game environments

---

## Learning Objectives

This project demonstrates:

* Neuroevolution
* Genetic Algorithms
* Neural Networks
* Reinforcement Learning Concepts
* Game AI Development
* Evolutionary Computation

---

## Acknowledgements

* Pygame for game development
* NEAT-Python for neuroevolution
* Flappy Bird for inspiration

---

## License

This project is open-source and available under the MIT License.

---

⭐ If you found this project interesting, consider giving it a star and experimenting with different NEAT configurations to see how evolution shapes intelligent gameplay!
