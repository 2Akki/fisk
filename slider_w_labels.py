import pygame
from pygame_widgets.slider import Slider

class Slider_w_labels(Slider):

    def __init__(self, screen, i, minV, maxV, text,
                 width=200, height=10, step=0.01):

        self.screen = screen
        self.i = i
        self.label_text = text

        self.font = pygame.font.SysFont(None,20)

        self.label_surf = self.font.render(self.label_text, True,(255,255,255))

        super().__init__(
            screen,
            190,
            40 + i*40,
            width,
            height,
            min=minV,
            max=maxV,
            step=step
        )

    def draw(self):

        super().draw()

        valsf = self.font.render(
            f"{self.getValue():.2f}",
            True,
            (255,255,255)
        )

        self.screen.blit(self.label_surf,(10,30+self.i*40))
        self.screen.blit(valsf,(130,30+self.i*40))