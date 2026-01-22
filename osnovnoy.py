import pygame
import images


pygame.init()

INITIAL_BOARD = [
    ['r','n','b','q','k','b','n','r'],
    ['p','p','p','p','p','p','p','p'],
    [' ',' ',' ',' ',' ',' ',' ',' '],
    [' ',' ',' ',' ',' ',' ',' ',' '],
    [' ',' ',' ',' ',' ',' ',' ',' '],
    [' ',' ',' ',' ',' ',' ',' ',' '],
    ['P','P','P','P','P','P','P','P'],
    ['R','N','B','Q','K','B','N','R']
]
board = [row[:] for row in INITIAL_BOARD]

black = ['r','n','b','q','k','p']
white = ['R','N','B','Q','K','P']

cell = 100
side = 8 * cell
screen = pygame.display.set_mode((side, side))
pygame.display.set_caption('Шахматы')


def restart_game():
    global board, flag, posclik, name

    for i in range(8):
        for j in range(8):
            board[i][j] = INITIAL_BOARD[i][j]

    flag = 0
    posclik = 0
    name = 0

def hod_true(pos, name, flag):
    hod_t = []
    row, col = pos
    if name == ' ':
        return False

    if name == 'P' and flag % 2 == 0:
        if board[row-1][col] == ' ' and board[row-2][col] == ' ' and row == 6:
            hod_t.append((row-1, col))
            hod_t.append((row-2, col))
        else:
            if board[row-1][col] == ' ':
                hod_t.append((row-1, col))
        if row > 0 and col > 0 and board[row - 1][col - 1] in black:
            hod_t.append((row - 1, col - 1))
        if row > 0 and col < 7 and board[row - 1][col + 1] in black:
            hod_t.append((row - 1, col + 1))

    if name == 'p' and flag % 2 != 0:
        if board[row+1][col] == ' ' and board[row+2][col] == ' ' and row == 1:
            hod_t.append((row+1, col))
            hod_t.append((row+2, col))
        else:
            if board[row+1][col] == ' ':
                hod_t.append((row+1, col))
        if row < 7 and col > 0 and board[row + 1][col - 1] in white:
            hod_t.append((row + 1, col - 1))
        if row < 7 and col < 7 and board[row + 1][col + 1] in white:
            hod_t.append((row + 1, col + 1))

    if name == 'N' and flag % 2 == 0:
        knight_moves = [
            (-2, -1), (-2, 1), (-1, -2), (-1, 2),
            (1, -2), (1, 2), (2, -1), (2, 1)
        ]

        for dr, dc in knight_moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board[new_row][new_col]
                if target == ' ' or target in black:
                    hod_t.append((new_row, new_col))

    if name == 'n' and flag % 2 != 0:
        knight_moves = [
            (-2, -1), (-2, 1), (-1, -2), (-1, 2),
            (1, -2), (1, 2), (2, -1), (2, 1)
        ]

        for dr, dc in knight_moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board[new_row][new_col]
                if target == ' ' or target in white:
                    hod_t.append((new_row, new_col))

    if name == 'R' and flag % 2 == 0:
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in directions:
            for i in range(1, 8):
                new_row, new_col = row + dr * i, col + dc * i
                if 0 <= new_row < 8 and 0 <= new_col < 8:
                    target = board[new_row][new_col]
                    if target == ' ':
                        hod_t.append((new_row, new_col))
                    elif target in black:
                        hod_t.append((new_row, new_col))
                        break
                    else:
                        break
                else:
                    break

    if name == 'r' and flag % 2 != 0:
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in directions:
            for i in range(1, 8):
                new_row, new_col = row + dr * i, col + dc * i
                if 0 <= new_row < 8 and 0 <= new_col < 8:
                    target = board[new_row][new_col]
                    if target == ' ':
                        hod_t.append((new_row, new_col))
                    elif target in white:
                        hod_t.append((new_row, new_col))
                        break
                    else:
                        break
                else:
                    break

    if name == 'B' and flag % 2 == 0:
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        for dr, dc in directions:
            for i in range(1, 8):
                new_row, new_col = row + dr * i, col + dc * i
                if 0 <= new_row < 8 and 0 <= new_col < 8:
                    target = board[new_row][new_col]
                    if target == ' ':
                        hod_t.append((new_row, new_col))
                    elif target in black:
                        hod_t.append((new_row, new_col))
                        break
                    else:
                        break
                else:
                    break

    if name == 'b' and flag % 2 != 0:
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        for dr, dc in directions:
            for i in range(1, 8):
                new_row, new_col = row + dr * i, col + dc * i
                if 0 <= new_row < 8 and 0 <= new_col < 8:
                    target = board[new_row][new_col]
                    if target == ' ':
                        hod_t.append((new_row, new_col))
                    elif target in white:
                        hod_t.append((new_row, new_col))
                        break
                    else:
                        break
                else:
                    break

    if name == 'Q' and flag % 2 == 0:
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1),
                      (-1, -1), (-1, 1), (1, -1), (1, 1)]
        for dr, dc in directions:
            for i in range(1, 8):
                new_row, new_col = row + dr * i, col + dc * i
                if 0 <= new_row < 8 and 0 <= new_col < 8:
                    target = board[new_row][new_col]
                    if target == ' ':
                        hod_t.append((new_row, new_col))
                    elif target in black:
                        hod_t.append((new_row, new_col))
                        break
                    else:
                        break
                else:
                    break

    if name == 'q' and flag % 2 != 0:
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1),
                      (-1, -1), (-1, 1), (1, -1), (1, 1)]
        for dr, dc in directions:
            for i in range(1, 8):
                new_row, new_col = row + dr * i, col + dc * i
                if 0 <= new_row < 8 and 0 <= new_col < 8:
                    target = board[new_row][new_col]
                    if target == ' ':
                        hod_t.append((new_row, new_col))
                    elif target in white:
                        hod_t.append((new_row, new_col))
                        break
                    else:
                        break
                else:
                    break

    if name == 'K' and flag % 2 == 0:
        king_moves = [(-1, -1), (-1, 0), (-1, 1),
                      (0, -1),          (0, 1),
                      (1, -1),  (1, 0),  (1, 1)]
        for dr, dc in king_moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board[new_row][new_col]
                if target == ' ' or target in black:
                    hod_t.append((new_row, new_col))

    if name == 'k' and flag % 2 != 0:
        king_moves = [(-1, -1), (-1, 0), (-1, 1),
                      (0, -1),          (0, 1),
                      (1, -1),  (1, 0),  (1, 1)]
        for dr, dc in king_moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board[new_row][new_col]
                if target == ' ' or target in white:
                    hod_t.append((new_row, new_col))

    return hod_t


def draw_field():
    colors = [(236, 236, 208), (114, 149, 81)]

    for row in range(8):
        for col in range(8):
            color = colors[(col + row) % 2]
            rect = pygame.Rect(cell * col, cell * row, cell, cell)
            pygame.draw.rect(screen, color, rect)
draw_field()

def draw_figures():
    for row in range(8):
        for col in range(8):
            if board[row][col] !=' ':
                if board[row][col] in images.figures_black:
                    screen.blit(images.figures_black[board[row][col]], (col * cell + 18, row * cell + 18))
                elif board[row][col] in images.figures_white:
                    screen.blit(images.figures_white[board[row][col]], (col * cell + 18, row * cell + 18))


def pos_cell(x, y):
    xc = x//100
    yc = y//100
    return (yc, xc)



posclik = 0
name = 0
flag = 0 #очередность хода
running = True
hod_t = False
while running:
    draw_field()
    draw_figures()
    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart_game()
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pos_cell(event.pos[0], event.pos[1])
            if board[pos[0]][pos[1]] != ' ':
                hod_t = hod_true(pos, board[pos[0]][pos[1]], flag)
                posclik = pos
                name = board[posclik[0]][posclik[1]]
        if event.type == pygame.MOUSEBUTTONUP:
            pos = pos_cell(event.pos[0], event.pos[1])
            if posclik == 0:
                continue
            if pos in hod_t:
                board[pos[0]][pos[1]] = name
                board[posclik[0]][posclik[1]] = ' '
                flag += 1
                posclik = 0
                name = 0
            else:
                posclik = 0
                name = 0


pygame.quit()
