import pygame

class Car:
    def __init__(self, x, y):
        self.image = pygame.Surface((50, 100))
        self.image.fill((0, 128, 255))
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 7

    def move(self, direction):
        if direction == "left":
            self.rect.x -= self.speed
        elif direction == "right":
            self.rect.x += self.speed

    def draw(self, screen):
        screen.blit(self.image, self.rect)