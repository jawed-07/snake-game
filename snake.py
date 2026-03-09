import pygame
import random

pygame.init()

# Screen settings
width = 600
height = 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game")

# Colors
white = (255,255,255)
green = (0,255,0)
red = (255,0,0)
black = (0,0,0)

snake_block = 10
snake_speed = 10

clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 30)
score_font = pygame.font.SysFont("arial", 25)

def show_score(score):
    value = score_font.render("Score: " + str(score), True, white)
    screen.blit(value, [10, 10])

def draw_snake(snake_block, snake_list):
    for block in snake_list:
        pygame.draw.rect(screen, green, [block[0], block[1], snake_block, snake_block])

def game():
    game_over = False
    game_close = False

    x = width / 2
    y = height / 2

    x_change = 0
    y_change = 0

    snake_list = []
    snake_length = 1

    foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10
    foody = round(random.randrange(0, height - snake_block) / 10.0) * 10

    speed = snake_speed

    while not game_over:

        while game_close:
            screen.fill(black)
            msg = font.render("Game Over! Press C to Restart or Q to Quit", True, red)
            screen.blit(msg, [80, 180])

            show_score(snake_length - 1)

            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False

                    if event.key == pygame.K_c:
                        game()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT:
                    x_change = -snake_block
                    y_change = 0

                elif event.key == pygame.K_RIGHT:
                    x_change = snake_block
                    y_change = 0

                elif event.key == pygame.K_UP:
                    y_change = -snake_block
                    x_change = 0

                elif event.key == pygame.K_DOWN:
                    y_change = snake_block
                    x_change = 0

        if x >= width or x < 0 or y >= height or y < 0:
            game_close = True

        x += x_change
        y += y_change

        screen.fill(black)

        pygame.draw.rect(screen, red, [foodx, foody, snake_block, snake_block])

        snake_head = []
        snake_head.append(x)
        snake_head.append(y)
        snake_list.append(snake_head)

        if len(snake_list) > snake_length:
            del snake_list[0]

        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True

        draw_snake(snake_block, snake_list)

        show_score(snake_length - 1)

        pygame.display.update()

        if x == foodx and y == foody:

            foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10
            foody = round(random.randrange(0, height - snake_block) / 10.0) * 10

            snake_length += 1
            speed += 1   # Increase speed

        clock.tick(speed)

    pygame.quit()
    quit()

game()