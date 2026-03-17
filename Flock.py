class Flock:
    def __init__(self, fishes):
        self.fishes = fishes

    def update(self, separationFactor, tooClose, cohesionFactor, visibleDistance, alignmentFactor):
        for fish in self.fishes:
            fish.update(self.fishes, separationFactor, tooClose, cohesionFactor, visibleDistance, alignmentFactor)
       
    def draw(self, screen):
        for fish in self.fishes:
            fish.draw(screen)
       
       

