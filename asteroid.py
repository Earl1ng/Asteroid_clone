import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event



class Asteroid(CircleShape):
    def __init__(self, x, y, radius, generation=0, score_value=1):
        super().__init__(x, y, radius)
        self.generation = generation
        self.score_value = score_value

        if radius > ASTEROID_MIN_RADIUS * 2:
            base_score = 0 # large
        elif radius > ASTEROID_MIN_RADIUS:
            base_score = 0 # medium
        else:
            base_score = 1 # small

        self.score_value = base_score * score_value
        
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        
        angle = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        child_generation = self.generation + 1
        
        if new_radius > ASTEROID_MIN_RADIUS:

            child_speed_mult = 1.25
            child_score = 1
        else:
            child_speed_mult = 2

        if child_generation == 1:
            child_score = 5
        elif child_generation == 2:
            child_score = 25
        else:
            child_score = 100

        
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius, child_generation, child_score)
        asteroid1.velocity = self.velocity.rotate(angle) * child_speed_mult
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius, child_generation, child_score)
        asteroid2.velocity = self.velocity.rotate(-angle) * child_speed_mult
        