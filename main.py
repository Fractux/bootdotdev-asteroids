import pygame
import sys
from constants import *
from logger import log_state, log_event
from circleshape import CircleShape
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}\n")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # FPS limiting vars
    clock = pygame.time.Clock()
    dt = 0.0
    counter = 0.0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    avatar = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        pygame.Surface.fill(screen, (0,0,0))

        #avatar.draw(screen)
        #avatar.update(dt)
        updatable.update(dt)
        for item in drawable:
            item.draw(screen)

        for rock in asteroids:
            if rock.collides_with(avatar):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for projectile in shots:
                if rock.collides_with(projectile):
                    log_event("asteroid_shot")
                    #rock.kill()
                    rock.split()
                    projectile.kill()

        pygame.display.flip()

        dt = clock.tick(60) / 1000
        #print(dt)
        counter += dt
        if counter >= 5.0:
            print(f"{counter:.4f} seconds has elapsed")
            counter = 0.0

        
if __name__ == "__main__":
    main()
