import pygame
from vector import *

class EpsitenAndFriends:
    def __init__(self, position, velocity, fish_img, screen, size=(30, 30),maxvelocity=2):
        self.position = position
        self.velocity = velocity
        self.screen = screen
        self.maxvelocity=maxvelocity

     
        self.fish_img = pygame.transform.scale(fish_img, size)

        
        self.width, self.height = self.fish_img.get_size()

    def update(self, fishes, separationFactor, tooClose, cohesionFactor, visibleDistance, alignmentFactor):
        sep = self.separation(fishes, tooClose, separationFactor)
        ali = self.alignment(fishes, visibleDistance, alignmentFactor)
        coh = self.cohesion(fishes, visibleDistance, cohesionFactor)
        self.velocity += sep + ali + coh
        if self.velocity.getLength() > self.maxvelocity:
            self.velocity = self.velocity.normalize() * self.maxvelocity
        self.screenConfinementBounce()
        self.position += self.velocity
    def draw(self, screen):
        screen.blit(self.fish_img, (self.position.x, self.position.y))

    def screenConfinementBounce(self):
        screen_width = self.screen.get_width()
        screen_height = self.screen.get_height()

    
        if self.position.x < 0:
            self.position.x = 0
            self.velocity.x = abs(self.velocity.x)  
        elif self.position.x > screen_width - self.width:
            self.position.x = screen_width - self.width
            self.velocity.x = -abs(self.velocity.x)  

        if self.position.y < 0:
            self.position.y = 0
            self.velocity.y = abs(self.velocity.y)  
        elif self.position.y > screen_height - self.height:
            self.position.y = screen_height - self.height
            self.velocity.y = -abs(self.velocity.y) 

    def separation(self, flockfishes, tooClose=40, separationfactor=0.5):
        separationvector = Vector(0, 0)

        for fish in flockfishes:
            if fish != self:
                distance = self.position.distance(fish.position)

                if distance < tooClose and distance != 0:
                    diff = self.position - fish.position
                    diff = diff.normalize()
                    separationvector += diff

        return separationvector * separationfactor
    

    def alignment(self, flockfishes, visibledistance=60, alignmentfactor=0.05):
        alignmentvector = Vector(0, 0)
        count = 0

        for fish in flockfishes:
            if fish != self:
                distance = self.position.distance(fish.position)

                if distance < visibledistance:
                    alignmentvector += fish.velocity
                    count += 1

        if count > 0:
            alignmentvector /= count
            alignmentvector = alignmentvector - self.velocity

        if alignmentvector.getLength() > 0:
            return alignmentvector.normalize() * alignmentfactor
        return Vector(0,0)
    

    def cohesion(self, flockfishes, visibledistance=80, cohesionfactor=0.005):
        cohesionvector = Vector(0, 0)
        count = 0

        for fish in flockfishes:
            if fish != self:
                distance = self.position.distance(fish.position)

                if distance < visibledistance:
                    cohesionvector += fish.position
                    count += 1

        if count > 0:
            cohesionvector /= count
            cohesionvector = cohesionvector - self.position
        if cohesionvector.getLength() > 0:
            return cohesionvector.normalize() * cohesionfactor
        return Vector(0,0)
        
    def collide_with(self, other):
        dx = other.position.x - self.position.x
        dy = other.position.y - self.position.y
        distance = (dx**2 + dy**2) ** 0.5

        min_distance = (self.width + other.width) / 2

        if distance < min_distance and distance != 0:
            overlap = min_distance - distance

            push_x = dx / distance * overlap / 2
            push_y = dy / distance * overlap / 2

          
            self.position.x -= push_x
            self.position.y -= push_y
            other.position.x += push_x
            other.position.y += push_y

            
            self.velocity, other.velocity = other.velocity, self.velocity
