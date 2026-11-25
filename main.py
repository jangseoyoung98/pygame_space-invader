import pygame as py
from objects.fighter import Fighter
from objects.alien import Alien
from constants import *


py.init()

py.key.set_repeat(100,500) #delay, interval 추가 (키 딜레이, 반복되는 것)
screen = py.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

py.display.set_caption("수능 피하기")

clock = py.time.Clock()

fighter = Fighter()

aliens = []
for y in range(3):      # y: 0, 1, 2
    for x in range(4):  # x: 0, 1, 2, 3
        alien = Alien()
        aliens.append(alien)
        alien.x = 70 + 50 * x
        alien.y = 100 + 70 * y

# (2) 필요한 변수 선언
speed = 100     # 속도
direction = 0    # 방향 : 왼쪽 -1 / 오른쪽 + 1

running = True
while running:

    dt = clock.tick(FPS) / 1000 # (2) '초' 단위로 사용하기 위해 /1000

    #1) 이벤트 처리(키보드, 마우스 등)
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
            break

        if event.type == py.KEYDOWN:
            if event.key == py.K_LEFT:
                # fighter.x -= 10 -> (1) 키를 누르면 쭉 나가지 못함
                direction = -1
            elif event.key == py.K_RIGHT:
                # fighter.x += 10
                direction = +1

        if event.type == py.KEYUP:
            if event.key in [py.K_LEFT, py.K_RIGHT]:
                direction = 0

    distance = speed * direction * dt
    fighter.x += distance


    #2) 게임 캐릭터 위치 정의

    #3) 충돌 처리

    #4) 화면에 그리기
    screen.fill((0,0,0))
    fighter.draw(screen)
    
    for alien in aliens:
        alien.draw(screen)
       

    py.display.update()

py.quit()