from EpsitenAndFriends import EpsitenAndFriends
from vector import Vector
class OrangeFish(EpsitenAndFriends):
    def __init__(self, position, velocity, fish_img, screen, prey):
        super().__init__(position, velocity, fish_img, screen)
        self.otherFlock_fishes = prey 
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
    def update(self, flock_fishes, separationFactor, tooClose, cohesionFactor, visibleDistance, alignmentFactor):
     
        hunt_change = super().cohesion(self.otherFlock_fishes, visibledistance=400, cohesionfactor=0.1)
        self.position += hunt_change
        
        
        for bluefish in self.otherFlock_fishes:  
            if self.position.distance(bluefish.position) < 10:  
                self.otherFlock_fishes.remove(bluefish)  
                if bluefish in flock_fishes:
                    flock_fishes.remove(bluefish)  
        
       
        super().update(flock_fishes, separationFactor, tooClose, cohesionFactor, visibleDistance, alignmentFactor)