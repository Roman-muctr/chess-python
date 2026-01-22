import pygame

figures_white = {
    'K': pygame.image.load("фигуры/king_w.png"),
    'Q': pygame.image.load("фигуры/queen_w.png"),
    'B': pygame.image.load("фигуры/bishop_w.png"),
    'N': pygame.image.load("фигуры/knight_w.png"),
    'R': pygame.image.load("фигуры/piece_w.png"),
    'P': pygame.image.load("фигуры/pawn_w.png"),
}

figures_black = {
    'k': pygame.image.load("фигуры/king_b.png"),
    'q': pygame.image.load("фигуры/queen_b.png"),
    'b': pygame.image.load("фигуры/bishop_b.png"),
    'n': pygame.image.load("фигуры/knight_b.png"),
    'r': pygame.image.load("фигуры/piece_b.png"),
    'p': pygame.image.load("фигуры/pawn_b.png"),
}

hod = pygame.image.load("фигуры/hod")