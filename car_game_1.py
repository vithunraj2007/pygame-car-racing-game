import pygame, time, random, sys

pygame.init()

# Constants
W, H = 800, 600
BLACK  = (0, 0, 0)
WHITE  = (255, 255, 255)
RED    = (255, 0, 0)
GREEN  = (0, 200, 0)
BLUE   = (0, 0, 200)
YELLOW = (255, 255, 0)
GRAY   = (100, 100, 100)
DKGRAY = (60, 60, 60)

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Car Racing Game")
clock = pygame.time.Clock()

pause = False
scroll = 0

def draw_player(x, y):
    pygame.draw.rect(screen, BLUE,  (x+10, y,    36, 60))
    pygame.draw.rect(screen, WHITE, (x+14, y+8,  12, 10))
    pygame.draw.rect(screen, WHITE, (x+30, y+8,  12, 10))
    pygame.draw.rect(screen, BLACK, (x+5,  y+5,  10, 18))
    pygame.draw.rect(screen, BLACK, (x+41, y+5,  10, 18))
    pygame.draw.rect(screen, BLACK, (x+5,  y+40, 10, 18))
    pygame.draw.rect(screen, BLACK, (x+41, y+40, 10, 18))

def draw_obstacle(x, y):
    pygame.draw.rect(screen, RED,   (x+10, y,    36, 60))
    pygame.draw.rect(screen, WHITE, (x+14, y+40, 12, 10))
    pygame.draw.rect(screen, WHITE, (x+30, y+40, 12, 10))
    pygame.draw.rect(screen, BLACK, (x+5,  y+5,  10, 18))
    pygame.draw.rect(screen, BLACK, (x+41, y+5,  10, 18))
    pygame.draw.rect(screen, BLACK, (x+5,  y+40, 10, 18))
    pygame.draw.rect(screen, BLACK, (x+41, y+40, 10, 18))

def draw_road(offset):
    screen.fill(DKGRAY)
    pygame.draw.rect(screen, GRAY,   (110, 0, 580, H))
    pygame.draw.rect(screen, WHITE,  (108, 0, 4,   H))
    pygame.draw.rect(screen, WHITE,  (688, 0, 4,   H))
    for y in range(-100, H+100, 80):
        yy = (y + offset) % (H + 100) - 100
        pygame.draw.rect(screen, YELLOW, (397, yy, 6, 45))

def draw_text(msg, size, color, cx, cy):
    font = pygame.font.SysFont('Arial', size, bold=True)
    surf = font.render(msg, True, color)
    rect = surf.get_rect(center=(cx, cy))
    screen.blit(surf, rect)

def button(msg, x, y, w, h, col, hcol, action=None):
    mx, my = pygame.mouse.get_pos()
    clicked = pygame.mouse.get_pressed()[0]
    hover = x < mx < x+w and y < my < y+h
    pygame.draw.rect(screen, hcol if hover else col, (x, y, w, h), border_radius=8)
    pygame.draw.rect(screen, WHITE, (x, y, w, h), 2, border_radius=8)
    draw_text(msg, 20, WHITE, x+w//2, y+h//2)
    if hover and clicked and action:
        time.sleep(0.2)
        {'play': countdown, 'quit': quit_game,
         'intro': instructions, 'menu': intro_loop,
         'pause': paused, 'unpause': unpaused}[action]()

def quit_game():
    pygame.quit(); sys.exit()

def show_hud(passed, score, level):
    draw_text(f"DODGED: {passed}", 22, WHITE,  80, 20)
    draw_text(f"SCORE:  {score}",  22, YELLOW, 80, 45)
    draw_text(f"LEVEL:  {level}",  22, GREEN,  80, 70)

def intro_loop():
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT: quit_game()
        screen.fill(DKGRAY)
        pygame.draw.rect(screen, GRAY, (110, 0, 580, H))
        draw_player(330, 200)
        draw_obstacle(430, 200)
        draw_text("CAR  RACING", 80, YELLOW, W//2, 100)
        draw_text("Dodge the red cars!", 26, WHITE, W//2, 185)
        button("START",    200, 420, 150, 55, GREEN,     (0,255,0),   "play")
        button("HOW TO PLAY", 365, 420, 190, 55, BLUE,  (0,80,255),  "intro")
        button("QUIT",     570, 420, 120, 55, (180,0,0), RED,         "quit")
        pygame.display.update()
        clock.tick(50)

def instructions():
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT: quit_game()
        screen.fill(DKGRAY)
        pygame.draw.rect(screen, GRAY, (110, 0, 580, H))
        draw_text("HOW TO PLAY", 60, YELLOW, W//2, 70)
        lines = [
            ("LEFT Arrow", "Move LEFT",   220),
            ("RIGHT Arrow","Move RIGHT",  290),
            ("A Key",      "Speed UP",    360),
            ("B Key",      "Slow DOWN",   430),
            ("P Key",      "PAUSE",       500),
        ]
        for key, desc, yy in lines:
            pygame.draw.rect(screen, BLUE, (180, yy-18, 180, 36), border_radius=6)
            draw_text(key,  20, WHITE,  270, yy)
            draw_text("->", 20, YELLOW, 375, yy)
            draw_text(desc, 20, WHITE,  480, yy)
        button("BACK", 320, 540, 160, 50, (100,0,150), (150,0,200), "menu")
        pygame.display.update()
        clock.tick(30)

def paused():
    global pause
    pause = True
    while pause:
        for e in pygame.event.get():
            if e.type == pygame.QUIT: quit_game()
        screen.fill(DKGRAY)
        pygame.draw.rect(screen, GRAY, (110, 0, 580, H))
        draw_text("PAUSED", 80, YELLOW, W//2, 200)
        button("CONTINUE",  150, 400, 160, 55, GREEN,     (0,255,0),  "unpause")
        button("RESTART",   330, 400, 160, 55, BLUE,      (0,80,255), "play")
        button("MAIN MENU", 510, 400, 160, 55, (180,0,0), RED,        "menu")
        pygame.display.update()
        clock.tick(30)

def unpaused():
    global pause
    pause = False

def countdown():
    for n in ["3", "2", "1", "GO!"]:
        draw_road(0)
        draw_player(W//2 - 28, H - 120)
        draw_text(n, 120, YELLOW, W//2, H//2)
        pygame.display.update()
        clock.tick(1)
    game_loop()

def game_loop():
    global scroll
    x = W // 2 - 28
    y = H - 120
    x_change = 0
    speed = 6
    obs_x = random.randint(140, 620)
    obs_y = -120
    obs_h = 60
    passed = score = level = 0
    scroll = 0

    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT: quit_game()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_LEFT:  x_change = -6
                if e.key == pygame.K_RIGHT: x_change =  6
                if e.key == pygame.K_a:     speed = min(speed+2, 20)
                if e.key == pygame.K_b:     speed = max(speed-2, 3)
                if e.key == pygame.K_p:     paused()
            if e.type == pygame.KEYUP:
                if e.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    x_change = 0

        x = max(115, min(x + x_change, 675))
        scroll += speed

        draw_road(scroll)
        draw_obstacle(obs_x, obs_y)
        draw_player(x, y)
        show_hud(passed, score, level)
        button("PAUSE", 655, 8, 120, 40, BLUE, (0,80,255), "pause")

        obs_y += speed

        if obs_y > H:
            obs_y  = -120
            obs_x  = random.randint(140, 620)
            passed += 1
            score   = passed * 10
            if passed % 5 == 0:
                level += 1
                speed  = min(speed+1, 20)
                draw_road(scroll)
                draw_text(f"LEVEL {level}!", 90, YELLOW, W//2, H//2)
                pygame.display.update()
                time.sleep(1.5)

        if x < 115 or x > 675:
            crash(score); return

        if (obs_y + obs_h > y) and (obs_y < y + 60):
            if (x + 56 > obs_x + 10) and (x + 10 < obs_x + 46):
                crash(score); return

        pygame.display.update()
        clock.tick(60)

def crash(score):
    for _ in range(30):
        draw_road(scroll)
        draw_text("CRASH!",              80, RED,    W//2, H//2 - 60)
        draw_text(f"Score: {score}",     40, YELLOW, W//2, H//2 + 20)
        draw_text("Going to menu...",    28, WHITE,  W//2, H//2 + 80)
        pygame.display.update()
        clock.tick(20)
    time.sleep(1)
    intro_loop()

intro_loop()
