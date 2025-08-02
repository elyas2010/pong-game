import pygame
import random
import sys


pygame.init()
WIDTH, HEIGHT = 500, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("لعبة السلة والتفاحة")


WHITE = (255, 255, 255)
BROWN = (139, 69, 19)
RED = (255, 0, 0)


basket_width, basket_height = 100, 20
basket_x = WIDTH // 2 - basket_width // 2
basket_y = HEIGHT - basket_height - 10
basket_speed = 7


apple_radius = 15
apple_x = random.randint(apple_radius, WIDTH - apple_radius)
apple_y = 0
apple_speed = 5


score = 0
font = pygame.font.SysFont(None, 36)


clock = pygame.time.Clock()
running = True
while running:
    screen.fill(WHITE)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and basket_x > 0:
        basket_x -= basket_speed
    if keys[pygame.K_RIGHT] and basket_x < WIDTH - basket_width:
        basket_x += basket_speed

   
    apple_y += apple_speed

    
    if apple_y > HEIGHT:
        apple_y = 0
        apple_x = random.randint(apple_radius, WIDTH - apple_radius)


    if (basket_y < apple_y + apple_radius < basket_y + basket_height and
            basket_x < apple_x < basket_x + basket_width):
        score += 1
        apple_y = 0
        apple_x = random.randint(apple_radius, WIDTH - apple_radius)


    pygame.draw.rect(screen, BROWN, (basket_x, basket_y, basket_width, basket_height))
  
    pygame.draw.circle(screen, RED, (apple_x, apple_y), apple_radius)

    score_text = font.render(f"لنقاط: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
