# Car Racing Game

## Overview
This is a simple 2D car racing game built using Pygame. The player controls a car to avoid obstacles while tracking their score. The game features keyboard input for movement, collision detection, and background music.

## Features
- Control the car using keyboard inputs (left and right).
- Avoid obstacles that appear on the road.
- Score tracking based on the time survived and obstacles avoided.
- Background music and sound effects for an immersive experience.

## Installation
To run this game, you need to have Python and Pygame installed. You can install the required dependencies using the following command:

```
pip install -r requirements.txt
```

## Running the Game
To start the game, run the following command in your terminal:

```
python src/main.py
```

## Controls
- **Left Arrow**: Move the car left.
- **Right Arrow**: Move the car right.

## File Structure
```
car-racing-game
├── src
│   ├── main.py        # Entry point of the game
│   ├── car.py         # Car class for player control
│   ├── obstacle.py     # Obstacle class for road hazards
│   ├── game.py        # Game logic and state management
│   ├── music.py       # Background music and sound effects
│   └── utils.py       # Utility functions
├── requirements.txt   # Dependencies
└── README.md          # Project documentation
```

## License
This project is open-source and available for modification and distribution. Enjoy the game!