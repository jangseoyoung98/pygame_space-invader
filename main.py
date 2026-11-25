import pygame as py

py.init()

screen_width = 480
screen_height = 640

py.key.set_repeat(500,500) #delay, interval 추가 (키 딜레이, 반복되는 것)
screen = py.display.set_mode((screen_width,screen_height))

py.display.set_caption("수능 피하기")

clock = py.time.Clock()

image = py.image.load("assets/images/fighter.png")
image = py.transform.scale(image, (image.get_width()*2, image.get_height()*2))
x = screen_width/2 - image.get_width()/2
y = screen_height - image.get_height() - 10 # 마진 10

running = True
while running:

    dt = clock.tick(30)

    #1) 이벤트 처리(키보드, 마우스 등)

    #2) 게임 캐릭터 위치 정의

    #3) 충돌 처리

    #4) 화면에 그리기
    screen.fill((0,0,0)) # 화면을 매 프레임마다 새로 지워야 함! -> 이전 프레임의 그림을 지우는 기능
    screen.blit(image, (x,y))

    py.display.update()

py.quit()