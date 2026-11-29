
import pygame
import sys
import random
import math

pygame.init()

# pantalla
WIDTH, HEIGHT = 400, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

# tablero
rows, cols = 3, 3
margin = 60
board_size = WIDTH - margin * 2
square = board_size // cols
line = 5

# colores
board_bg = (255, 185, 200)          
bg = (255, 170, 190)    
line_color = (245, 140, 162)  
xcolor = (145, 9, 45)         
ocolor = (239, 231, 200)     
text_color = (255, 255, 255)
button_color = (245, 140, 162)   
button_hover = (255, 150, 180)  

font = pygame.font.SysFont(None, 40)

# juego
board = [[None for _ in range(cols)] for _ in range(rows)]
player = "X"
game_over = False
mode = "menu"
winner_text = ""
win_line = None
win_player = None
win_progress = 0
win_anim = 0.0095

# ia
ai_delay = 600
ai_timer = 0
ai_waiting = False

# botones
pvp_button = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 - 40, 200, 50)
ai_button = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 30, 200, 50)

# lineas rectas
def draw_rect_line(surface, color, start, end, thickness):
    x1, y1 = start
    x2, y2 = end

    dx = x2 - x1
    dy = y2 - y1
    length = math.hypot(dx, dy)

    if length == 0:
        return

    angle = math.atan2(dy, dx)

    rect = pygame.Surface((length, thickness), pygame.SRCALPHA)
    rect.fill(color)

    rotated = pygame.transform.rotate(rect, -math.degrees(angle))
    rect_center = ((x1 + x2) / 2, (y1 + y2) / 2)

    surface.blit(rotated, rotated.get_rect(center=rect_center))

# figuras
def draw_lines():
    for i in range(1, rows):
        pygame.draw.line(screen, line_color, (margin, margin + i * square), (margin + board_size, margin + i * square), line)

    for i in range(1, cols):
        pygame.draw.line(screen, line_color, (margin + i * square, margin), (margin + i * square, margin + board_size), line)

def draw_figures():
    for r in range(rows):
        for c in range(cols):
            x = margin + c * square
            y = margin + r * square

            if board[r][c] == "X":
                draw_rect_line(screen, xcolor, (x+15, y+15), (x+square-15, y+square-15), 10)

                draw_rect_line(screen, xcolor, (x+square-15, y+15), (x+15, y+square-15), 10)

            elif board[r][c] == "O":
                pygame.draw.circle(screen, ocolor, (x+square//2, y+square//2), square//3, 8)

def draw_text(text):
    render = font.render(text, True, text_color)
    screen.blit(render, render.get_rect(center=(WIDTH//2, HEIGHT - 25)))

def draw_menu():
    screen.fill(bg)

    title = font.render("TIC TAC TOE", True, text_color)
    screen.blit(title, title.get_rect(center=(WIDTH//2, 100)))

    mouse = pygame.mouse.get_pos()

    color = button_hover if pvp_button.collidepoint(mouse) else button_color
    pygame.draw.rect(screen, color, pvp_button, border_radius=10)
    screen.blit(font.render("PvP", True, text_color),
                font.render("PvP", True, text_color).get_rect(center=pvp_button.center))

    color = button_hover if ai_button.collidepoint(mouse) else button_color
    pygame.draw.rect(screen, color, ai_button, border_radius=10)
    screen.blit(font.render("Computer", True, text_color),
                font.render("Computer", True, text_color).get_rect(center=ai_button.center))


def draw_win_line():
    global win_progress

    if win_line:
        (x1, y1), (x2, y2) = win_line

        if win_progress < 1:
            win_progress += win_anim
            if win_progress > 1:
                win_progress = 1

        currentx = x1 + (x2 - x1) * win_progress
        currenty = y1 + (y2 - y1) * win_progress

        color = ocolor if win_player == "O" else xcolor

        draw_rect_line(screen, color, (x1, y1), (currentx, currenty), 12)

# logica
def win_check(p):
    global win_line, win_player, win_progress

    for r in range(rows):
        if all(board[r][c] == p for c in range(cols)):
            y = margin + r * square + square // 2
            win_line = ((margin, y), (margin + board_size, y))
            win_player = p
            win_progress = 0
            return True

    for c in range(cols):
        if all(board[r][c] == p for r in range(rows)):
            x = margin + c * square + square // 2
            win_line = ((x, margin), (x, margin + board_size))
            win_player = p
            win_progress = 0
            return True

    if all(board[i][i] == p for i in range(rows)):
        win_line = ((margin, margin), (margin + board_size, margin + board_size))
        win_player = p
        win_progress = 0
        return True

    if all(board[i][rows - i - 1] == p for i in range(rows)):
        win_line = ((margin + board_size, margin), (margin, margin + board_size))
        win_player = p
        win_progress = 0
        return True

    return False

def check_win_simple(p):
    for r in range(rows):
        if all(board[r][c] == p for c in range(cols)):
            return True
    for c in range(cols):
        if all(board[r][c] == p for r in range(rows)):
            return True
    if all(board[i][i] == p for i in range(rows)):
        return True
    if all(board[i][rows - i - 1] == p for i in range(rows)):
        return True
    return False

def is_draw():
    return all(all(cell is not None for cell in row) for row in board)

def restart():
    global board, player, game_over, winner_text, win_line, win_player, win_progress, ai_waiting
    board = [[None for _ in range(cols)] for _ in range(rows)]
    player = "X"
    game_over = False
    winner_text = ""
    win_line = None
    win_player = None
    win_progress = 0
    ai_waiting = False

def get_best_move():
    for r in range(rows):
        for c in range(cols):
            if board[r][c] is None:
                board[r][c] = "O"
                if check_win_simple("O"):
                    board[r][c] = None
                    return (r, c)
                board[r][c] = None

    for r in range(rows):
        for c in range(cols):
            if board[r][c] is None:
                board[r][c] = "X"
                if check_win_simple("X"):
                    board[r][c] = None
                    return (r, c)
                board[r][c] = None

    empty = [(r, c) for r in range(rows) for c in range(cols) if board[r][c] is None]
    return random.choice(empty) if empty else None

# loop
while True:
    screen.fill(bg)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if mode == "menu":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    mode = "pvp"; restart()
                if event.key == pygame.K_2:
                    mode = "ai"; restart()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if pvp_button.collidepoint(event.pos):
                    mode = "pvp"; restart()
                if ai_button.collidepoint(event.pos):
                    mode = "ai"; restart()

        elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            x, y = event.pos
            if margin < x < margin + board_size and margin < y < margin + board_size:
                row = (y - margin) // square
                col = (x - margin) // square

                if board[row][col] is None:
                    board[row][col] = player

                    if win_check(player):
                        winner_text = f"{player} wins!"
                        game_over = True
                    elif is_draw():
                        winner_text = "Draw!"
                        game_over = True
                    else:
                        if mode == "pvp":
                            player = "O" if player == "X" else "X"
                        else:
                            player = "O"
                            ai_waiting = True
                            ai_timer = pygame.time.get_ticks()

        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            mode = "menu"
            restart()

    if mode == "ai" and ai_waiting and not game_over:
        if pygame.time.get_ticks() - ai_timer > ai_delay:
            move = get_best_move()
            if move:
                r, c = move
                board[r][c] = "O"

            if win_check("O"):
                winner_text = "O wins!"
                game_over = True
            elif is_draw():
                winner_text = "Draw!"
                game_over = True
            else:
                player = "X"

            ai_waiting = False

    if mode == "menu":
        draw_menu()
    else:
        pygame.draw.rect(screen, board_bg, (margin, margin, board_size, board_size), border_radius=12)
    
        draw_lines()
        draw_figures()
        draw_win_line()
    
        if game_over:
            draw_text(winner_text)

    pygame.display.update()