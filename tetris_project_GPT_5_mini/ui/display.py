
import pygame
from config import CELL_SIZE

class Display:
    def __init__(self, screen, grid, game_state):
        self.screen = screen
        self.grid = grid
        self.game_state = game_state

    def render(self, current_piece, next_piece):
        self.screen.fill((0,0,0))
        # Draw grid blocks
        for y,row in enumerate(self.grid.grid):
            for x,cell in enumerate(row):
                if cell:
                    pygame.draw.rect(self.screen, cell, (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))
        # Draw current piece
        for x,y in current_piece.get_coords():
            if y>=0:
                pygame.draw.rect(self.screen, current_piece.color, (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))
