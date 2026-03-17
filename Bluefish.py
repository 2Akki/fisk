from EpsitenAndFriends import EpsitenAndFriends
from vector import Vector
class BlueFish(EpsitenAndFriends):
    def __init__(self, position, velocity, fish_img, screen, predators):
        super().__init__(position, velocity, fish_img, screen)
        self.otherFlock_fishes = predators

    def update(self, flock_fishes, separationFactor, tooClose, cohesionFactor, visibleDistance, alignmentFactor):
        flee_vector = self.computeFleeVector()
        self.velocity += flee_vector
        super().update(flock_fishes, separationFactor, tooClose, cohesionFactor, visibleDistance, alignmentFactor)
        self.getEatenOnCollision()

    def computeFleeVector(self):
        flee = Vector(0, 0)
        flee_strength = 0.4  
        for predator in self.otherFlock_fishes:
            distance = self.position.distance(predator.position)
            if distance < 130 and distance != 0: 
                diff = self.position - predator.position
                diff = diff.normalize() * (150 - distance)  
                flee += diff
        if flee.getLength() > 0:
            return flee.normalize() * flee_strength
        return Vector(0, 0)

    def die(self, flock_fishes):
        if self in flock_fishes:
            flock_fishes.remove(self)

    def checkCollision(self, otherFish):
        return self.position.distance(otherFish.position) < 10

    def getEatenOnCollision(self):
        for predator in self.otherFlock_fishes:
            if self.checkCollision(predator):
                self.die(self.otherFlock_fishes)
                break