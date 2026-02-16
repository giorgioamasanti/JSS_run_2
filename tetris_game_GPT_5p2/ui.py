import pygame
from constants import *

class UI:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 20)

    def draw_panel(self, score, state):
        pygame.draw.rect(self.screen, GRAY, (350, 50, 130, 300))
        self.draw_text(f"Score: {score}", 360, 60)
        self.draw_text(f"State: {state}", 360, 90)

    def draw_text(self, text, x, y):
        surface = self.font.render(text, True, WHITE)
        self.screen.blit(surface, (x, y))
