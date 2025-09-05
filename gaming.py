import pygame
import time
import random

# Pygame ishga tushirish
pygame.init()

# Ekran o‘lchami
window_x = 720
window_y = 480

# Raqamlar uchun font
font = pygame.font.SysFont('times new roman', 20)

# O‘yin oynasi
game_window = pygame.display.set_mode((window_x, window_y))
pygame.display.set_caption('Snake Game 🐍')

# Ranglar
black = pygame.Color(0, 0, 0)
white = pygame.Color(255, 255, 255)
red = pygame.Color(255, 0, 0)
green = pygame.Color(0, 255, 0)

# FPS controller
fps = pygame.time.Clock()

# Ilon boshlang‘ich joyi
snake_position = [100, 50]
snake_body = [[100, 50], [90, 50], [80, 50]]

# Meva joyi
fruit_position = [random.randrange(1, (window_x//10)) * 10,
                  random.randrange(1, (window_y//10)) * 10]
fruit_spawn = True

# Yo‘nalish
direction = 'DOWN'
change_to = direction

# Hisob
score = 0


# Score chiqarish
def show_score(color, size, x, y):
    score_font = pygame.font.SysFont('times new roman', size)
    score_surface = score_font.render('Score : ' + str(score), True, color)
    score_rect = score_surface.get_rect()
    score_rect.midtop = (x, y)
    game_window.blit(score_surface, score_rect)


# O‘yinni tugatish
def game_over():
    my_font = pygame.font.SysFont('times new roman', 50)
    GO_surface = my_font.render('Game Over!', True, red)
    GO_rect = GO_surface.get_rect()
    GO_rect.midtop = (window_x / 2, window_y / 4)
    game_window.blit(GO_surface, GO_rect)
    show_score(red, 30, window_x / 2, window_y / 2)
    pygame.display.flip()
    time.sleep(2)
    pygame.quit()
    quit()


# Asosiy o‘yin loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                change_to = 'UP'
            if event.key == pygame.K_DOWN:
                change_to = 'DOWN'
            if event.key == pygame.K_LEFT:
                change_to = 'LEFT'
            if event.key == pygame.K_RIGHT:
                change_to = 'RIGHT'

    # Yo‘nalishni tekshirish (teskari yurib ketmaslik uchun)
    if change_to == 'UP' and not direction == 'DOWN':
        direction = 'UP'
    if change_to == 'DOWN' and not direction == 'UP':
        direction = 'DOWN'
    if change_to == 'LEFT' and not direction == 'RIGHT':
        direction = 'LEFT'
    if change_to == 'RIGHT' and not direction == 'LEFT':
        direction = 'RIGHT'

    # Ilonni harakatlantirish
    if direction == 'UP':
        snake_position[1] -= 10
    if direction == 'DOWN':
        snake_position[1] += 10
    if direction == 'LEFT':
        snake_position[0] -= 10
    if direction == 'RIGHT':
        snake_position[0] += 10

    # Ilon tana
    snake_body.insert(0, list(snake_position))
    if snake_position[0] == fruit_position[0] and snake_position[1] == fruit_position[1]:
        score += 10
        fruit_spawn = False
    else:
        snake_body.pop()

    if not fruit_spawn:
        fruit_position = [random.randrange(1, (window_x//10)) * 10,
                          random.randrange(1, (window_y//10)) * 10]
    fruit_spawn = True

    # O‘yin oynasi
    game_window.fill(black)

    for pos in snake_body:
        pygame.draw.rect(game_window, green,
                         pygame.Rect(pos[0], pos[1], 10, 10))

    pygame.draw.rect(game_window, white, pygame.Rect(
        fruit_position[0], fruit_position[1], 10, 10))

    # O‘yin tugash shartlari
    if snake_position[0] < 0 or snake_position[0] > (window_x-10):
        game_over()
    if snake_position[1] < 0 or snake_position[1] > (window_y-10):
        game_over()

    for block in snake_body[1:]:
        if snake_position[0] == block[0] and snake_position[1] == block[1]:
            game_over()

    # Score chiqarish
    show_score(white, 20, 50, 20)

    # Oynani yangilash
    pygame.display.update()

    # Tezlik
    fps.tick(15)
