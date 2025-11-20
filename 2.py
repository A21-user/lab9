import pygame, random, sys, time  # random places food at random grid cells
pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 620, 400
BLOCK_SIZE = 20
INITIAL_SPEED = 10

WHITE = (255, 250, 255)  # manage colors
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
ORANGE = (255, 165, 0)
CYAN = (0, 200, 255)  

FOOD_LIFETIME = 5  #сколько секунд еда живёт, потом исчезает

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("snake")
font = pygame.font.Font(None, 30)  


def draw_text(text, x, y, color=WHITE):
    """Draw text on the screen at position (x, y)."""
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))


def generate_food(snake_body):
    """
    Randomly generate food with different weights:
    - pos: random free cell not overlapping with snake
    - value: 1, 2 or 3 (weight of food)
      1 → обычная еда (часто)
      2 → более ценная (реже)
      3 → самая редкая
    - created: время появления (для таймера)
    """
    while True:
        x = random.randint(0, (SCREEN_WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        y = random.randint(0, (SCREEN_HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE

        if (x, y) not in snake_body:
            value = random.choices([1, 2, 3], weights=[60, 30, 10])[0]
            timestamp = time.time()
            return {'pos': (x, y), 'value': value, 'created': timestamp}


def draw_snake(snake_body):
    """Draw snake segments."""
    for segment in snake_body:
        pygame.draw.rect(screen, GREEN, (*segment, BLOCK_SIZE, BLOCK_SIZE))


def draw_food(food):
    """
    Draw food with color depending on its weight:
    1 → ORANGE
    2 → RED
    3 → CYAN
    """
    if food['value'] == 1:
        color = ORANGE
    elif food['value'] == 2:
        color = RED
    else:
        color = CYAN

    pygame.draw.rect(screen, color, (*food['pos'], BLOCK_SIZE, BLOCK_SIZE))


def game():
    snake = [(100, 100), (80, 100), (60, 100)]
    direction = "RIGHT"
    food = generate_food(snake)
    score = 0
    level = 1
    speed = INITIAL_SPEED
    clock = pygame.time.Clock()
    running = True

    while running:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                elif event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"
                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"

        head_x, head_y = snake[0]
        if direction == "UP":
            head_y -= BLOCK_SIZE
        elif direction == "DOWN":
            head_y += BLOCK_SIZE
        elif direction == "LEFT":
            head_x -= BLOCK_SIZE
        elif direction == "RIGHT":
            head_x += BLOCK_SIZE

        if (head_x < 0 or head_x >= SCREEN_WIDTH or
            head_y < 0 or head_y >= SCREEN_HEIGHT or
            (head_x, head_y) in snake):
            break  

        snake.insert(0, (head_x, head_y))

        if (head_x, head_y) == food['pos']:
            score += food['value']

            food = generate_food(snake)

            if score % 5 == 0:
                level += 1
                speed += 2
        else:
            snake.pop()

        elapsed = time.time() - food['created']   
        if elapsed > FOOD_LIFETIME:
            #еда "исчезает" и появляется в другом месте
            food = generate_food(snake)

        draw_snake(snake)
        draw_food(food)

        draw_text(f"Score: {score}", 10, 10)
        draw_text(f"Level: {level}", 500, 10)
        draw_text("Food: 1=orange, 2=red, 3=cyan", 150, 370, WHITE)

        time_left = max(0, int(FOOD_LIFETIME - (time.time() - food['created'])))
        draw_text(f"Food timer: {time_left}", 250, 10, ORANGE)

        pygame.display.update()
        clock.tick(speed)

    screen.fill(BLACK)
    draw_text("YOU LOSE", SCREEN_WIDTH // 2 - 60, SCREEN_HEIGHT // 2 - 10, RED)
    pygame.display.update()
    time.sleep(2)
    pygame.quit()
    sys.exit()


game()
