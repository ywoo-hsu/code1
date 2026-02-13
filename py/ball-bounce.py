import pygame
import sys

# 1. 초기화 및 설정
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball with Obstacle")

# 색상
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
RED = (255, 50, 50)
BLACK = (0, 0, 0)

# 공 설정
ball_radius = 15
ball_pos = [100, 100]
ball_speed = [5, 4]

# 장애물 설정 (중앙에 위치)
# pygame.Rect(x, y, width, height)
obstacle_rect = pygame.Rect(300, 225, 200, 150)

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 공 위치 업데이트
    ball_pos[0] += ball_speed[0]
    ball_pos[1] += ball_speed[1]

    # 공을 나타내는 가상의 Rect (충돌 계산용)
    ball_rect = pygame.Rect(ball_pos[0] - ball_radius, ball_pos[1] - ball_radius, 
                            ball_radius * 2, ball_radius * 2)

    # 2. 외벽 충돌 검사
    if ball_pos[0] - ball_radius <= 0 or ball_pos[0] + ball_radius >= WIDTH:
        ball_speed[0] = -ball_speed[0]
    if ball_pos[1] - ball_radius <= 0 or ball_pos[1] + ball_radius >= HEIGHT:
        ball_speed[1] = -ball_speed[1]

    # 3. 중앙 장애물 충돌 검사
    if ball_rect.colliderect(obstacle_rect):
        # 어느 방향에서 부딪혔는지 계산
        # 좌/우측 충돌
        if abs(ball_rect.right - obstacle_rect.left) < 10 or abs(ball_rect.left - obstacle_rect.right) < 10:
            ball_speed[0] = -ball_speed[0]
        # 상/하단 충돌
        if abs(ball_rect.bottom - obstacle_rect.top) < 10 or abs(ball_rect.top - obstacle_rect.bottom) < 10:
            ball_speed[1] = -ball_speed[1]

    # 4. 그리기
    screen.fill(WHITE)
    
    # 장애물 그리기
    pygame.draw.rect(screen, RED, obstacle_rect)
    # 테두리
    pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, HEIGHT), 5)
    # 공 그리기
    pygame.draw.circle(screen, BLUE, (int(ball_pos[0]), int(ball_pos[1])), ball_radius)

    pygame.display.flip()
    clock.tick(60)