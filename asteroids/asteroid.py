import pygame
import random
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from circleshape import CircleShape
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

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
        new_ang = self.velocity.rotate(angle)
        sec_new_ang = self.velocity.rotate(-angle)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        new_ast = Asteroid(self.position.x, self.position.y, new_rad)
        new_ast.velocity = new_ang * 1.2
        sec_ast = Asteroid(self.position.x, self.position.y, new_rad)
        sec_ast.velocity = sec_new_ang * 1.2
