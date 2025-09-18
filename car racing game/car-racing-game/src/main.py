import pygame
import sys
from game import Game

def show_start_screen(screen):
    font = pygame.font.SysFont(None, 64)
    small_font = pygame.font.SysFont(None, 36)
    screen.fill((30, 30, 30))
    title = font.render("2D Car Racing Game", True, (255, 255, 255))
    prompt = small_font.render("Press SPACE to Start", True, (200, 200, 200))
    screen.blit(title, (screen.get_width() // 2 - title.get_width() // 2, 200))
    screen.blit(prompt, (screen.get_width() // 2 - prompt.get_width() // 2, 320))
    pygame.display.flip()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    waiting = False

def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("2D Car Racing Game")
    
    show_start_screen(screen)
    game = Game(screen)
    clock = pygame.time.Clock()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if game.game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                game.reset()
        
        game.update()
        game.draw()
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()