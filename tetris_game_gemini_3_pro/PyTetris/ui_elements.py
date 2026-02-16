import pygame
from settings import *

class Button:
    def __init__(self, x, y, width, height, text, font, action_code):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.action_code = action_code
        self.hovered = False

    def draw(self, surface):
        color = LIGHT_GRAY if self.hovered else GRAY
        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, WHITE, self.rect, 2) # Border
        
        text_surf = self.font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def check_hover(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

class ControlPanel:
    def __init__(self, surface, font):
        self.surface = surface
        self.font = font
        self.buttons = []
        self.setup_buttons()

    def setup_buttons(self):
        btn_w, btn_h = 160, 40
        start_x = GRID_WIDTH + (PANEL_WIDTH - btn_w) // 2
        
        # Y positions
        self.buttons.append(Button(start_x, 300, btn_w, btn_h, "Start / Resume", self.font, 'START'))
        self.buttons.append(Button(start_x, 350, btn_w, btn_h, "Pause", self.font, 'PAUSE'))
        self.buttons.append(Button(start_x, 400, btn_w, btn_h, "Settings", self.font, 'SETTINGS'))
        self.buttons.append(Button(start_x, 450, btn_w, btn_h, "High Scores", self.font, 'HIGHSCORE'))

    def draw(self, score, level, state_text):
        # Draw Background
        pygame.draw.rect(self.surface, BLACK, (GRID_WIDTH, 0, PANEL_WIDTH, SCREEN_HEIGHT))
        pygame.draw.line(self.surface, BORDER_COLOR, (GRID_WIDTH, 0), (GRID_WIDTH, SCREEN_HEIGHT), 2)

        # Draw Labels
        title = self.font.render("PYTETRIS", True, WHITE)
        self.surface.blit(title, (GRID_WIDTH + 50, 30))

        score_lbl = self.font.render(f"Score: {score}", True, WHITE)
        self.surface.blit(score_lbl, (GRID_WIDTH + 20, 100))

        level_lbl = self.font.render(f"Level: {level}", True, WHITE)
        self.surface.blit(level_lbl, (GRID_WIDTH + 20, 140))

        state_lbl = self.font.render(state_text, True, GREEN if state_text == "PLAYING" else RED)
        self.surface.blit(state_lbl, (GRID_WIDTH + 20, 200))

        # Draw Buttons
        for btn in self.buttons:
            btn.draw(self.surface)
