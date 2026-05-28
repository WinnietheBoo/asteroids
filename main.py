import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

	#Grouping related initialization
	clock = pygame.time.Clock()
	dt = 0

	asteroids = pygame.sprite.Group()
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable,)
	Shot.containers = (shots, updatable, drawable)

	player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
	asteroidfield = AsteroidField()

	while True:

		#Update the clock at the very end of the loop
		dt = clock.tick(60)/1000

		#Handle events
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return

		#Separate the drawing logic from the event logic
		#Wipe screen clean for next frame
		screen.fill("black")

		#Update the position of all game objects
		updatable.update(dt)

		#Check all asteroids for collisions with bullet
		for enemy in asteroids:
			for bullet in shots:
				if bullet.collides_with(enemy):
					log_event("asteroid_shot")
					bullet.kill()
					enemy.split()

		#Check all asteroids for collisions with the player
		for enemy in asteroids:
			if enemy.collides_with(player):
				log_event("player_hit")
				print("Game Over")
				sys.exit()

		#Draw objects in group drawable on screen
		for obj in drawable:
			obj.draw(screen)

		pygame.display.flip()

if __name__ == "__main__":
	main()
