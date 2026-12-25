
import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Super Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)
big_font = pygame.font.SysFont(None, 45)

# Colors
BLACK = (15, 15, 25)
GREEN = (0, 220, 50)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 180, 255)

# Select level
level = 0

while level == 0:
    screen.fill(BLACK)

    title = big_font.render("SELECT LEVEL", True, GREEN)
    screen.blit(title, (190, 90))

    screen.blit(font.render("1 - EASY", True, WHITE), (250, 170))
    screen.blit(font.render("2 - MEDIUM", True, WHITE), (250, 210))
    screen.blit(font.render("3 - HARD", True, WHITE), (250, 250))

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                level = 8
            elif event.key == pygame.K_2:
                level = 12
            elif event.key == pygame.K_3:
                level = 18

# Snake settings
snake = [[100, 100], [90, 100], [80, 100]]
dx, dy = 10, 0

def new_position():
    return [random.randrange(0, 600, 10),
            random.randrange(0, 400, 10)]

apple = new_position()
bubble = None

score = 0
apples = 0
bubble_time = 0

running = True
game_over = False

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP and dy == 0:
                dx, dy = 0, -10
            elif event.key == pygame.K_DOWN and dy == 0:
                dx, dy = 0, 10
            elif event.key == pygame.K_LEFT and dx == 0:
                dx, dy = -10, 0
            elif event.key == pygame.K_RIGHT and dx == 0:
                dx, dy = 10, 0

    if not game_over:

        head = [snake[0][0] + dx, snake[0][1] + dy]
        snake.insert(0, head)

        # Eat apple
        if head == apple:
            score += 1
            apples += 1

            while True:
                apple = new_position()
                if apple not in snake:
                    break

            # Bonus bubble after 5 apples
            if apples == 5:
                apples = 0

                while True:
                    bubble = new_position()
                    if bubble not in snake and bubble != apple:
                        break

                bubble_time = pygame.time.get_ticks()

        else:
            snake.pop()

        # Eat bonus bubble
        if bubble is not None and head == bubble:
            score += 10
            bubble = None

        # Bubble disappears after 5 seconds
        if bubble is not None:
            if pygame.time.get_ticks() - bubble_time > 5000:
                bubble = None

        # Collision
        if (head[0] < 0 or head[0] >= 600 or
            head[1] < 0 or head[1] >= 400 or
            head in snake[1:]):
            game_over = True

    # Draw screen
    screen.fill(BLACK)

    # Draw snake body
    for part in snake[1:]:
        pygame.draw.circle(screen, GREEN,
                           (part[0]+5, part[1]+5), 7)

    # Draw snake head
    hx, hy = snake[0]
    pygame.draw.circle(screen, GREEN, (hx+5, hy+5), 8)

    # Draw eyes
    if dx == 10:
        eyes = [(hx+8, hy+2), (hx+8, hy+8)]
    elif dx == -10:
        eyes = [(hx+2, hy+2), (hx+2, hy+8)]
    elif dy == -10:
        eyes = [(hx+2, hy+2), (hx+8, hy+2)]
    else:
        eyes = [(hx+2, hy+8), (hx+8, hy+8)]

    for eye in eyes:
        pygame.draw.circle(screen, BLACK, eye, 2)

    # Draw apple
    pygame.draw.circle(screen, RED,
                       (apple[0]+5, apple[1]+5), 6)
    pygame.draw.line(screen, GREEN,
                     (apple[0]+5, apple[1]),
                     (apple[0]+7, apple[1]-5), 2)

    # Draw bonus bubble
    if bubble is not None:
        pygame.draw.circle(screen, BLUE,
                           (bubble[0]+5, bubble[1]+5), 9)
        pygame.draw.circle(screen, WHITE,
                           (bubble[0]+2, bubble[1]+2), 2)

        remaining = max(0, 5 - (
            pygame.time.get_ticks() - bubble_time
        ) // 1000)

        screen.blit(font.render(
            "Bonus: " + str(remaining) + "s",
            True, BLUE), (420, 10))

    # Scoreboard
    screen.blit(font.render(
        "Score: " + str(score), True, WHITE), (10, 10))

    if game_over:
        screen.blit(big_font.render(
            "GAME OVER!", True, RED), (210, 180))

    pygame.display.update()
    clock.tick(level)

pygame.quit()
