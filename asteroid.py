import pygame
from random import uniform
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        return pygame.draw.circle(screen, "white", self.position, self.radius, 2)
    
    def update(self, dt):
        self.move(dt)
    
    def move(self, dt):
        # forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            random_angle = uniform(0, 90)
            new_velocity_vectors = self.velocity.rotate(random_angle), self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid_1, new_asteroid_2 = Asteroid(self.position.x, self.position.x, new_radius), Asteroid(self.position.x, self.position.x, new_radius)
            new_asteroid_1.velocity = new_velocity_vectors[0] * 1.2
            new_asteroid_2.velocity = new_velocity_vectors[1] * 1.2
