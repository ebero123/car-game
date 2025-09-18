import pygame
import random
from car import Car
from obstacle import Obstacle
from music import play_collision_sound, play_bg_music

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.width, self.height = screen.get_size()
        self.car = Car(self.width // 2, self.height - 120)
        self.obstacles = []
        self.score = 0
        self.font = pygame.font.SysFont(None, 36)
        self.road_y = 0
        self.game_over = False
        play_bg_music()

    def spawn_obstacle(self):
        lane_width = self.width // 4
        lane = random.randint(0, 3)
        x = lane * lane_width + lane_width // 2
        self.obstacles.append(Obstacle(x, -100))

    def update(self):
        if self.game_over:
            return

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.car.move("left")
        if keys[pygame.K_RIGHT]:
            self.car.move("right")

        # Keep car within screen
        self.car.rect.x = max(0, min(self.car.rect.x, self.width - self.car.rect.width))

        # Road scroll
        self.road_y = (self.road_y + 6) % self.height

        # Spawn obstacles
        if random.randint(1, 30) == 1:
            self.spawn_obstacle()

        # Update obstacles
        for obs in self.obstacles:
            obs.update()
        self.obstacles = [obs for obs in self.obstacles if obs.rect.y < self.height + 100]

        # Collision detection
        for obs in self.obstacles:
            if self.car.rect.colliderect(obs.rect):
                play_collision_sound()
                self.game_over = True

        # Score
        self.score += 1

    def draw(self):
        # Draw scrolling road
        road_color = (50, 50, 50)
        self.screen.fill((30, 180, 30))
        pygame.draw.rect(self.screen, road_color, (self.width//4, 0, self.width//2, self.height))
        for i in range(0, self.height, 40):
            pygame.draw.rect(self.screen, (255,255,255), (self.width//2-5, (i+self.road_y)%self.height, 10, 30))

        # Draw car and obstacles
        self.car.draw(self.screen)
        for obs in self.obstacles:
            obs.draw(self.screen)

        # Draw score
        score_surf = self.font.render(f"Score: {self.score}", True, (255,255,255))
        self.screen.blit(score_surf, (10, 10))

        # Game over
        if self.game_over:
            over_surf = self.font.render("GAME OVER! Press R to Restart", True, (255,0,0))
            self.screen.blit(over_surf, (self.width//2 - over_surf.get_width()//2, self.height//2))

    def reset(self):
        self.car = Car(self.width // 2, self.height - 120)
        self.obstacles = []
        self.score = 0
        self.game_over = False