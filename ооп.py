import pygame
import images


class Piece:
    def __init__(self, color, position):
        self.color = color
        self.position = position
        self.has_moves = False

    def move(self, new_position):
        self.position = new_position





