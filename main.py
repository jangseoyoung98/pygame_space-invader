import pygame as py

py.init()

screen_width = 480
screen_height = 640

screen = py.display.set_mode((screen_width,screen_height))

py.display.set_caption("수능 피하기")

clock = py.time.Clock()

running = True
while running:

    dt = clock.tick(30)

    #1) 이벤트 처리(키보드, 마우스 등)

    #2) 게임 캐릭터 위치 정의

    #3) 충돌 처리

    #4) 화면에 그리기

    py.display.update()

py.quit()