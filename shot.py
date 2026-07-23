import pygame
from pygame.surface import Surface

from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH


class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOT_RADIUS)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def draw(self, screen: Surface) -> None:
        pygame.draw.circle(screen, "purple", self.position, self.radius, LINE_WIDTH)
