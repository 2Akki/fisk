import pygame
from vector import *

class LilKids:
    def __init__(self, position, velocity, fish_img, screen, size=(50, 50)):
        self.position = position
        self.velocity = velocity
        self.screen = screen

        # Scale image
        self.fish_img = pygame.transform.scale(fish_img, size)

        # Store width & height for collision/bounce
        self.width, self.height = self.fish_img.get_size()

    def update(self):
        self.screenConfinementBounce()
        self.position += self.velocity   # now works nicely

    def draw(self, screen):
        screen.blit(self.fish_img, (self.position.x, self.position.y))

    def screenConfinementBounce(self):
        screen_width = self.screen.get_width()
        screen_height = self.screen.get_height()

        # Bounce X
        if self.position.x < 0 or self.position.x > screen_width - self.width:
            self.velocity.x *= -1

        # Bounce Y
        if self.position.y < 0 or self.position.y > screen_height - self.height:
            self.velocity.y *= -1

    def collide_with(self, other):
        dx = other.position.x - self.position.x
        dy = other.position.y - self.position.y
        distance = (dx**2 + dy**2) ** 0.5

        min_distance = (self.width + other.width) / 2

        if distance < min_distance and distance != 0:
            overlap = min_distance - distance

            push_x = dx / distance * overlap / 2
            push_y = dy / distance * overlap / 2

            # Push them apart
            self.position.x -= push_x
            self.position.y -= push_y
            other.position.x += push_x
            other.position.y += push_y

            # Swap velocities (simple arcade bounce)
            self.velocity, other.velocity = other.velocity, self.velocity


