
import pygame
import random
import sys

pygame.init()


WIDTH = 500
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Car Racing Game")

clock = pygame.time.Clock()


GREEN = (35, 140, 55)
DARK_GREEN = (20, 100, 40)
GRAY = (65, 65, 65)
WHITE = (255, 255, 255)
RED = (220, 30, 30)
BLUE = (30, 100, 240)
YELLOW = (255, 220, 0)
BLACK = (0, 0, 0)


font = pygame.font.SysFont("Arial", 28, bold=True)
big_font = pygame.font.SysFont("Arial", 48, bold=True)


ROAD_LEFT = 70
ROAD_RIGHT = 430
ROAD_WIDTH = ROAD_RIGHT - ROAD_LEFT


CAR_WIDTH = 45
CAR_HEIGHT = 75
PLAYER_SPEED = 6


player_x = WIDTH // 2 - CAR_WIDTH // 2
player_y = HEIGHT - 120


enemies = []


score = 0
speed = 5
game_over = False
started = False
road_offset = 0
spawn_timer = 0


def draw_car(x, y, color):
    """Draw a simple car."""

    pygame.draw.rect(
        screen, color,
        (x, y + 10, CAR_WIDTH, CAR_HEIGHT - 20),
        border_radius=8
    )

    
    pygame.draw.rect(
        screen, (150, 210, 240),
        (x + 7, y + 18, CAR_WIDTH - 14, 18),
        border_radius=4
    )

    pygame.draw.rect(
        screen, (80, 140, 190),
        (x + 7, y + 43, CAR_WIDTH - 14, 15),
        border_radius=4
    )

    
    pygame.draw.rect(screen, BLACK, (x - 4, y + 18, 6, 17))
    pygame.draw.rect(screen, BLACK, (x + CAR_WIDTH - 2, y + 18, 6, 17))
    pygame.draw.rect(screen, BLACK, (x - 4, y + 48, 6, 17))
    pygame.draw.rect(screen, BLACK, (x + CAR_WIDTH - 2, y + 48, 6, 17))

    
    pygame.draw.rect(screen, YELLOW, (x + 5, y + 8, 9, 5))
    pygame.draw.rect(screen, YELLOW, (x + 31, y + 8, 9, 5))


def draw_road():
    """Draw road and scrolling lane markings."""

    screen.fill(GREEN)

    
    pygame.draw.rect(screen, DARK_GREEN, (0, 0, 55, HEIGHT))
    pygame.draw.rect(screen, DARK_GREEN, (445, 0, 55, HEIGHT))

    
    pygame.draw.rect(
        screen, GRAY,
        (ROAD_LEFT, 0, ROAD_WIDTH, HEIGHT)
    )

    
    pygame.draw.rect(
        screen, WHITE,
        (ROAD_LEFT, 0, 6, HEIGHT)
    )
    pygame.draw.rect(
        screen, WHITE,
        (ROAD_RIGHT - 6, 0, 6, HEIGHT)
    )

    
    for y in range(-80, HEIGHT, 100):
        pos = (y + road_offset) % (HEIGHT + 100) - 100

        pygame.draw.rect(
            screen, WHITE,
            (ROAD_LEFT + ROAD_WIDTH // 3 - 3,
             pos, 6, 50)
        )

        pygame.draw.rect(
            screen, WHITE,
            (ROAD_LEFT + 2 * ROAD_WIDTH // 3 - 3,
             pos, 6, 50)
        )


def spawn_enemy():
    """Create an enemy car in a random lane."""

    lane_width = ROAD_WIDTH // 3

    lane = random.randint(0, 2)

    x = ROAD_LEFT + lane * lane_width + (
        lane_width - CAR_WIDTH
    ) // 2

    enemy = {
        "x": x,
        "y": -CAR_HEIGHT,
        "color": random.choice([
            RED, BLUE, YELLOW,
            (180, 50, 200),
            (240, 130, 20)
        ])
    }

    enemies.append(enemy)


def reset_game():
    global player_x, score, speed
    global game_over, started, enemies
    global road_offset, spawn_timer

    player_x = WIDTH // 2 - CAR_WIDTH // 2
    score = 0
    speed = 5
    game_over = False
    started = True
    enemies = []
    road_offset = 0
    spawn_timer = 0


def draw_text(text, font_type, color, x, y):
    image = font_type.render(text, True, color)
    rect = image.get_rect(center=(x, y))
    screen.blit(image, rect)



running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if not started:
                if event.key == pygame.K_RETURN:
                    reset_game()

            elif game_over:
                if event.key == pygame.K_r:
                    reset_game()

    keys = pygame.key.get_pressed()

    if started and not game_over:

        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player_x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player_x += PLAYER_SPEED

        
        player_x = max(
            ROAD_LEFT + 10,
            min(player_x, ROAD_RIGHT - CAR_WIDTH - 10)
        )

        
        road_offset += speed

        
        spawn_timer += 1

        if spawn_timer >= max(25, 65 - speed * 3):
            spawn_enemy()
            spawn_timer = 0

        
        for enemy in enemies:
            enemy["y"] += speed

        
        enemies = [
            enemy for enemy in enemies
            if enemy["y"] < HEIGHT
        ]

        
        player_rect = pygame.Rect(
            player_x + 5,
            player_y + 8,
            CAR_WIDTH - 10,
            CAR_HEIGHT - 16
        )

        for enemy in enemies:

            enemy_rect = pygame.Rect(
                enemy["x"] + 5,
                enemy["y"] + 8,
                CAR_WIDTH - 10,
                CAR_HEIGHT - 16
            )

            if player_rect.colliderect(enemy_rect):
                game_over = True

        
        score += 1

        
        speed = 5 + score // 500

    
    if not started:

        screen.fill(GREEN)

        draw_text(
            "2D CAR RACING",
            big_font, WHITE,
            WIDTH // 2, 220
        )

        draw_text(
            "Avoid other cars!",
            font, WHITE,
            WIDTH // 2, 310
        )

        draw_text(
            "Press ENTER to Start",
            font, YELLOW,
            WIDTH // 2, 400
        )

        draw_text(
            "Use LEFT and RIGHT arrows",
            font, WHITE,
            WIDTH // 2, 460
        )

    else:

        draw_road()

        
        for enemy in enemies:
            draw_car(
                enemy["x"],
                enemy["y"],
                enemy["color"]
            )

        
        draw_car(player_x, player_y, BLUE)

        
        draw_text(
            "Score: " + str(score // 10),
            font, WHITE, 100, 35
        )

        draw_text(
            "Speed: " + str(speed),
            font, WHITE, 390, 35
        )

       
        if game_over:

            overlay = pygame.Surface(
                (WIDTH, HEIGHT),
                pygame.SRCALPHA
            )
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))

            draw_text(
                "GAME OVER",
                big_font, RED,
                WIDTH // 2, 260
            )

            draw_text(
                "Your Score: " + str(score // 10),
                font, WHITE,
                WIDTH // 2, 340
            )

            draw_text(
                "Press R to Restart",
                font, YELLOW,
                WIDTH // 2, 420
            )

            draw_text(
                "Press ESC to Quit",
                font, WHITE,
                WIDTH // 2, 470
            )

    pygame.display.update()

pygame.quit()
sys.exit()
