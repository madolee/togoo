
import pygame # 1. pygame 선언
import random
pygame.init()  # 2. pygame 초기화

# 3. pygame에 사용되는 전역변수 선언

WHITE = (125, 105, 255)
size = [500, 500]
screen = pygame.display.set_mode(size)

done = False
clock = pygame.time.Clock()


# 4. pygame 무한루프
def runGame():
    global done
    while not done:
        clock.tick(10)
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

       # 여기에 도형을 그리세요

        # where = screen, color=(0, 0, 255), rect = (x,y,width,height)
        # pygame.draw.rect(screen, (0, 0, 255), (0, 0, 200, 100))

       # pygame.draw.rect(screen, (0, 0, 255), (0, 0, 200, 100), 1)
        # where = screen, color=(0,0,255), 중심좌표(x,y)=(100,200), radius(반지름)=30 두깨
       #  pygame.draw.circle(screen, (0, 0, 255), (100, 200), 30)
       #  pygame.draw.circle(screen, (0, 0, 255), (100, 200), 40, 1)
       #  pygame.draw.circle(screen, (0, 0, 255), (160, 200), 30, 5)
       #  pygame.draw.circle(screen, (0, 0, 255), (220, 200), 30, 3)

        pygame.draw.line(screen, (255, 0, 0), (0, 30), (200, 0))
        pygame.draw.line(screen, (255, 0, 0), (0, 350 ), (200, 20), 3)
        pygame.draw.line(screen, (255, 0, 0), (0, 450), (200, 40), 6)

        # num_of_lines = 3
        # gap = 20
        # # 가로선
        # for y_idx in range(num_of_lines + 1):
        #     y_pos = y_idx * gap
        #     pygame.draw.line(screen, (255, 0, 0), (0, y_pos), (gap * num_of_lines, y_pos), 3)
        #
        # # 세로선
        # for x_idx in range(num_of_lines + 1):
        #     x_pos = (x_idx) * gap
        #     pygame.draw.line(screen, (255, 0, 0), (x_pos, 0), (x_pos, gap * num_of_lines), 3)

        # pygame.draw.circle(screen, (255, 0, 0), (100, 100), 30)
        # pygame.draw.circle(screen, (255, 255, 0), (100, 160), 30)
        # pygame.draw.circle(screen, (0, 255, 0), (100, 220), 30)
        # pygame.draw.rect(screen, (0, 0, 0), (40, 40, 120, 240), 1)
        # pygame.draw.line(screen, (0, 0, 0), (100, 280), (100, 380), 1)



        pygame.display.update()


runGame()
pygame.quit()