import random
import sys
import pygame

# -------------------- Settings --------------------
WIDTH = 500
HEIGHT = 700
FPS = 60
ROAD_WIDTH = 320
ROAD_LEFT = (WIDTH - ROAD_WIDTH) // 2
ROAD_RIGHT = ROAD_LEFT + ROAD_WIDTH
PLAYER_WIDTH = 48
PLAYER_HEIGHT = 82
ENEMY_WIDTH = 48
ENEMY_HEIGHT = 82

# Colours
GRASS = (38, 145, 65)
ROAD = (48, 48, 53)
ROAD_EDGE = (235, 235, 235)
LINE = (245, 220, 70)
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
RED = (220, 45, 45)
BLUE = (40, 125, 235)
ORANGE = (245, 145, 35)
PURPLE = (155, 80, 205)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Car Racing Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 28, bold=True)
small_font = pygame.font.SysFont("arial", 19)
large_font = pygame.font.SysFont("arial", 48, bold=True)


def draw_car(surface, x, y, colour):
    """Draw a simple car using shapes, so no image files are required."""
    car_rect = pygame.Rect(round(x), round(y), PLAYER_WIDTH, PLAYER_HEIGHT)

    # Wheels
    pygame.draw.rect(surface, BLACK, (car_rect.left - 5, car_rect.top + 13, 8, 22), border_radius=3)
    pygame.draw.rect(surface, BLACK, (car_rect.right - 3, car_rect.top + 13, 8, 22), border_radius=3)
    pygame.draw.rect(surface, BLACK, (car_rect.left - 5, car_rect.bottom - 35, 8, 22), border_radius=3)
    pygame.draw.rect(surface, BLACK, (car_rect.right - 3, car_rect.bottom - 35, 8, 22), border_radius=3)

    # Body and cabin
    pygame.draw.rect(surface, colour, car_rect, border_radius=10)
    pygame.draw.rect(surface, (175, 220, 240), (car_rect.left + 8, car_rect.top + 13, 32, 22), border_radius=6)
    pygame.draw.rect(surface, (175, 220, 240), (car_rect.left + 8, car_rect.top + 47, 32, 19), border_radius=5)

    # Headlights
    pygame.draw.rect(surface, (255, 245, 170), (car_rect.left + 5, car_rect.top + 3, 10, 6), border_radius=2)
    pygame.draw.rect(surface, (255, 245, 170), (car_rect.right - 15, car_rect.top + 3, 10, 6), border_radius=2)

    return car_rect


def draw_road(line_offset):
    screen.fill(GRASS)
    pygame.draw.rect(screen, ROAD, (ROAD_LEFT, 0, ROAD_WIDTH, HEIGHT))
    pygame.draw.rect(screen, ROAD_EDGE, (ROAD_LEFT, 0, 6, HEIGHT))
    pygame.draw.rect(screen, ROAD_EDGE, (ROAD_RIGHT - 6, 0, 6, HEIGHT))

    # Dashed lane markings
    lane_x1 = ROAD_LEFT + ROAD_WIDTH // 3
    lane_x2 = ROAD_LEFT + 2 * ROAD_WIDTH // 3
    for lane_x in (lane_x1, lane_x2):
        for y in range(-60, HEIGHT + 60, 100):
            pygame.draw.rect(screen, LINE, (lane_x - 3, y + line_offset, 6, 55))


def reset_game():
    player_x = WIDTH / 2 - PLAYER_WIDTH / 2
    player_y = HEIGHT - PLAYER_HEIGHT - 35
    enemies = []
    elapsed_time = 0.0
    spawn_timer = 0.0
    road_offset = 0
    game_over = False
    return player_x, player_y, enemies, elapsed_time, spawn_timer, road_offset, game_over
def show_game_over(score):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 165))
    screen.blit(overlay, (0, 0))

    title = large_font.render("GAME OVER", True, WHITE)
    score_text = font.render(f"Your Score: {score}", True, WHITE)
    restart_text = small_font.render("Press R to restart  |  Esc to quit", True, WHITE)

    screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 65)))
    screen.blit(score_text, score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
    screen.blit(restart_text, restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 55)))


# -------------------- Main game loop --------------------
player_x, player_y, enemies, elapsed_time, spawn_timer, road_offset, game_over = reset_game()
player_speed = 330  # pixels per second
base_enemy_speed = 260
score = 0
running = True

while running:
    # Delta time keeps movement similar on different computers.
    dt = min(clock.tick(FPS) / 1000.0, 0.05)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif game_over and event.key == pygame.K_r:
                player_x, player_y, enemies, elapsed_time, spawn_timer, road_offset, game_over = reset_game()
                score = 0

    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player_x -= player_speed * dt
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player_x += player_speed * dt

        # Keep the player inside the road.
        player_x = max(ROAD_LEFT + 12, min(player_x, ROAD_RIGHT - PLAYER_WIDTH - 12))

        elapsed_time += dt
        score = int(elapsed_time * 10)
        enemy_speed = base_enemy_speed + min(elapsed_time * 7, 180)
        road_offset = (road_offset + int(enemy_speed * dt)) % 100

        # Create enemy cars at random positions.
        spawn_timer += dt
        spawn_interval = max(0.48, 1.05 - elapsed_time * 0.008)
        if spawn_timer >= spawn_interval:
            spawn_timer = 0.0
            enemy_x = random.randint(ROAD_LEFT + 15, ROAD_RIGHT - ENEMY_WIDTH - 15)
            enemy_colour = random.choice([RED, ORANGE, PURPLE])
            enemies.append({"x": enemy_x, "y": -ENEMY_HEIGHT, "colour": enemy_colour})

        # Move enemies and remove cars that leave the screen.
        for enemy in enemies:
            enemy["y"] += enemy_speed * dt
        enemies = [enemy for enemy in enemies if enemy["y"] < HEIGHT + ENEMY_HEIGHT]

        # Check collisions.
        player_rect = pygame.Rect(round(player_x), round(player_y), PLAYER_WIDTH, PLAYER_HEIGHT)
        for enemy in enemies:
            enemy_rect = pygame.Rect(round(enemy["x"]), round(enemy["y"]), ENEMY_WIDTH, ENEMY_HEIGHT)
            if player_rect.colliderect(enemy_rect):
                game_over = True
                break

    # Draw everything.
    draw_road(road_offset)
    for enemy in enemies:
        draw_car(screen, enemy["x"], enemy["y"], enemy["colour"])
    draw_car(screen, player_x, player_y, BLUE)

    score_surface = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_surface, (18, 15))
    instruction = small_font.render("Move: Left/Right arrows or A/D", True, WHITE)
    screen.blit(instruction, (18, HEIGHT - 30))

    if game_over:
        show_game_over(score)

    pygame.display.flip()

pygame.quit()
sys.exit()
