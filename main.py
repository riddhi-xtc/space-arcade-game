
import pygame
import random
import sys

# ==========================================
# SPACE ARCADE V2.0 - NEON EDITION
# ==========================================

pygame.init()

WIDTH = 900
HEIGHT = 650

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("SPACE ARCADE V2.0")

clock = pygame.time.Clock()

# Neon colours
BLACK = (5, 5, 20)
WHITE = (240, 245, 255)
BLUE = (0, 220, 255)
PURPLE = (180, 50, 255)
PINK = (255, 40, 160)
GREEN = (0, 255, 150)
YELLOW = (255, 230, 0)
RED = (255, 60, 80)
DARK = (15, 15, 40)

# Fonts
font = pygame.font.SysFont("Arial", 25, bold=True)
small_font = pygame.font.SysFont("Arial", 18)
big_font = pygame.font.SysFont("Arial", 58, bold=True)

# Game states
MENU = "menu"
PLAYING = "playing"
PAUSED = "paused"
GAME_OVER = "game_over"

game_state = MENU

# Background stars
background_stars = []

for i in range(90):
    background_stars.append([
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT),
        random.randint(1, 3)
    ])

# ==========================================
# BUTTON FUNCTION
# ==========================================

def draw_button(text, x, y, width, height):
    rect = pygame.Rect(x, y, width, height)

    pygame.draw.rect(screen, DARK, rect, border_radius=12)
    pygame.draw.rect(screen, BLUE, rect, 2, border_radius=12)

    label = font.render(text, True, WHITE)
    screen.blit(label, label.get_rect(center=rect.center))

    return rect


def draw_text(text, font_type, colour, x, y):
    image = font_type.render(text, True, colour)
    screen.blit(image, image.get_rect(center=(x, y)))


# ==========================================
# BACKGROUND
# ==========================================

def draw_background():
    screen.fill(BLACK)

    for star in background_stars:
        pygame.draw.circle(
            screen,
            BLUE if star[2] == 3 else WHITE,
            (star[0], star[1]),
            star[2]
        )

        star[1] += star[2]

        if star[1] > HEIGHT:
            star[1] = 0
            star[0] = random.randint(0, WIDTH)


# ==========================================
# RESET GAME
# ==========================================

def reset_game():
    global player, asteroids, stars, bullets
    global score, lives, level, game_over_time

    player = pygame.Rect(425, 540, 50, 55)

    asteroids = []
    stars = []
    bullets = []

    for i in range(6):
        asteroids.append(
            pygame.Rect(
                random.randint(0, WIDTH - 40),
                random.randint(-700, -40),
                40, 40
            )
        )

    for i in range(4):
        stars.append(
            pygame.Rect(
                random.randint(0, WIDTH - 20),
                random.randint(-700, -20),
                20, 20
            )
        )

    score = 0
    lives = 3
    level = 1


# ==========================================
# DRAW SPACESHIP
# ==========================================

def draw_player():
    points = [
        (player.centerx, player.top),
        (player.left, player.bottom),
        (player.centerx, player.bottom - 15),
        (player.right, player.bottom)
    ]

    pygame.draw.polygon(screen, BLUE, points)
    pygame.draw.polygon(screen, WHITE, points, 2)

    pygame.draw.circle(
        screen, PURPLE,
        (player.centerx, player.centery + 5), 7
    )


# ==========================================
# HUD
# ==========================================

def draw_hud():
    pygame.draw.rect(screen, DARK, (10, 10, 880, 48),
                     border_radius=10)

    pygame.draw.rect(screen, BLUE, (10, 10, 880, 48),
                     2, border_radius=10)

    draw_text("SCORE: " + str(score), font, WHITE, 110, 34)
    draw_text("LIVES: " + str(lives), font, GREEN, 340, 34)
    draw_text("LEVEL: " + str(level), font, PURPLE, 560, 34)
    draw_text("P: PAUSE", small_font, YELLOW, 790, 34)


# ==========================================
# GAME OBJECTS
# ==========================================

reset_game()

player_speed = 6
bullet_speed = 9
shoot_delay = 250
last_shot = 0

# ==========================================
# MAIN GAME LOOP
# ==========================================

running = True

while running:

    clock.tick(60)

    mouse_position = pygame.mouse.get_pos()

    # ======================================
    # EVENTS
    # ======================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                if game_state == PLAYING:
                    game_state = PAUSED
                elif game_state == PAUSED:
                    game_state = PLAYING

            if game_state == PLAYING:

                if event.key == pygame.K_p:
                    game_state = PAUSED

                if event.key == pygame.K_SPACE:
                    now = pygame.time.get_ticks()

                    if now - last_shot >= shoot_delay:
                        bullets.append(
                            pygame.Rect(
                                player.centerx - 3,
                                player.top,
                                6, 18
                            )
                        )
                        last_shot = now

            elif game_state == PAUSED:

                if event.key == pygame.K_p:
                    game_state = PLAYING

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if game_state == MENU:

                    if play_button.collidepoint(mouse_position):
                        reset_game()
                        game_state = PLAYING

                    elif exit_button.collidepoint(mouse_position):
                        running = False

                elif game_state == PAUSED:

                    if resume_button.collidepoint(mouse_position):
                        game_state = PLAYING

                    elif restart_button.collidepoint(mouse_position):
                        reset_game()
                        game_state = PLAYING

                    elif menu_button.collidepoint(mouse_position):
                        game_state = MENU

                elif game_state == GAME_OVER:

                    if retry_button.collidepoint(mouse_position):
                        reset_game()
                        game_state = PLAYING

                    elif home_button.collidepoint(mouse_position):
                        game_state = MENU

    # ======================================
    # GAMEPLAY
    # ======================================

    if game_state == PLAYING:

        keys = pygame.key.get_pressed()

        # Arrow keys and WASD
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= player_speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += player_speed

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= player_speed

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += player_speed

        player.clamp_ip(screen.get_rect())

        # Level progression
        level = 1 + score // 100

        asteroid_speed = 3 + level

        # Move asteroids
        for asteroid in asteroids:

            asteroid.y += asteroid_speed

            if asteroid.top > HEIGHT:
                asteroid.x = random.randint(0, WIDTH - 40)
                asteroid.y = random.randint(-350, -40)

            if player.colliderect(asteroid):
                lives -= 1

                asteroid.y = -60
                asteroid.x = random.randint(0, WIDTH - 40)

                if lives <= 0:
                    game_state = GAME_OVER

        # Move collectible stars
        for star in stars:

            star.y += 4

            if star.top > HEIGHT:
                star.x = random.randint(0, WIDTH - 20)
                star.y = random.randint(-350, -20)

            if player.colliderect(star):
                score += 10

                star.y = -40
                star.x = random.randint(0, WIDTH - 20)

        # Move bullets
        for bullet in bullets:
            bullet.y -= bullet_speed

        bullets = [
            bullet for bullet in bullets
            if bullet.bottom > 0
        ]

        # Bullet and asteroid collision
        for bullet in bullets[:]:
            for asteroid in asteroids:

                if bullet.colliderect(asteroid):
                    score += 20

                    if bullet in bullets:
                        bullets.remove(bullet)

                    asteroid.x = random.randint(0, WIDTH - 40)
                    asteroid.y = random.randint(-400, -40)

                    break

    # ======================================
    # DRAW SCREENS
    # ======================================

    draw_background()

    if game_state == MENU:

        draw_text(
            "SPACE ARCADE",
            big_font, BLUE,
            WIDTH // 2, 170
        )

        draw_text(
            "NEON EDITION",
            font, PURPLE,
            WIDTH // 2, 225
        )

        play_button = draw_button(
            "PLAY GAME", 325, 300, 250, 60
        )

        exit_button = draw_button(
            "EXIT", 325, 390, 250, 60
        )

        draw_text(
            "COLLECT STARS  |  AVOID ASTEROIDS",
            small_font, WHITE,
            WIDTH // 2, 500
        )

        draw_text(
            "Arrow keys / WASD to move   SPACE to shoot",
            small_font, YELLOW,
            WIDTH // 2, 535
        )

    elif game_state == PLAYING:

        draw_hud()

        draw_player()

        # Draw asteroids
        for asteroid in asteroids:
            pygame.draw.circle(
                screen, RED, asteroid.center, 20
            )
            pygame.draw.circle(
                screen, PINK, asteroid.center, 20, 2
            )

        # Draw stars
        for star in stars:
            pygame.draw.circle(
                screen, YELLOW, star.center, 10
            )
            pygame.draw.circle(
                screen, WHITE, star.center, 4
            )

        # Draw bullets
        for bullet in bullets:
            pygame.draw.rect(
                screen, BLUE, bullet,
                border_radius=5
            )
            pygame.draw.rect(
                screen, WHITE, bullet, 1,
                border_radius=5
            )

    elif game_state == PAUSED:

        draw_hud()
        draw_player()

        draw_text(
            "GAME PAUSED",
            big_font, PURPLE,
            WIDTH // 2, 200
        )

        resume_button = draw_button(
            "RESUME", 325, 280, 250, 55
        )

        restart_button = draw_button(
            "RESTART", 325, 355, 250, 55
        )

        menu_button = draw_button(
            "MAIN MENU", 325, 430, 250, 55
        )

    elif game_state == GAME_OVER:

        draw_text(
            "GAME OVER",
            big_font, RED,
            WIDTH // 2, 210
        )

        draw_text(
            "FINAL SCORE: " + str(score),
            font, WHITE,
            WIDTH // 2, 285
        )

        retry_button = draw_button(
            "PLAY AGAIN", 325, 350, 250, 55
        )

        home_button = draw_button(
            "MAIN MENU", 325, 425, 250, 55
        )

    pygame.display.flip()

pygame.quit()
sys.exit()