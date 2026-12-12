import random

import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()

paddle = pygame.Rect(350, 550, 100, 20)
ball = pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30)
ball_speed = 5

score = 0
missed = 0
font = pygame.font.SysFont(None, 40)
ball2 = pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30)
ball2_speed = 3

running = True
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # UPDATE
    if missed < 3:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            paddle.x -= 8
        if keys[pygame.K_RIGHT]:
            paddle.x += 8
        paddle.clamp_ip(screen.get_rect())

        ball.y += ball_speed
        ball2.y += ball2_speed

        if paddle.colliderect(ball):
            score += 1
            ball_speed += 1
            ball.topleft = (random.randint(0, WIDTH - 30), 0)

        if ball.top > HEIGHT:
            missed += 1
            ball.topleft = (random.randint(0, WIDTH - 30), 0)

        if paddle.colliderect(ball2):
            score += 1
            ball2_speed += 1
            ball2.topleft = (random.randint(0, WIDTH - 30), 0)

        if ball2.top > HEIGHT:
            missed += 1
            ball2.topleft = (random.randint(0, WIDTH - 30), 0)

    # DRAW
    screen.fill((20, 70, 45))
    pygame.draw.rect(screen, (255, 230, 120), paddle, border_radius=6)
    pygame.draw.ellipse(screen, (240, 70, 70), ball)
    pygame.draw.ellipse(screen, (100, 180, 255), ball2)
    screen.blit(
        font.render(f"Score: {score}   Missed: {missed}", True, (255, 255, 255)),
        (10, 10),
    )

    if missed >= 3:
        game_over_text = font.render("GAME OVER", True, (255, 255, 255))
        screen.blit(
            game_over_text,
            (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2),
        )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

