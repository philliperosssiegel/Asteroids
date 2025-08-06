import pygame
from constants import *
from player import Player

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0 #initial delta time
    
    # Create groups to manage various objects 
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        # player.update(dt)

        for instance in updatable:
            instance.update(dt)
        
        for instance in drawable:
            instance.draw(screen)

        # player.draw(screen) # draw a player polygon (triangle, with a circle hitbox) 
        pygame.display.flip()

        dt = game_clock.tick(60) / 1000 #lock fps to 60 and update the delta time

if __name__ == "__main__":
    main()
