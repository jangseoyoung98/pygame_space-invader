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

image_alien = py.image.load("assets/images/alien1.png")
image_alien = py.transform.scale(image_alien, (image_alien.get_width()*2, image_alien.get_height()*2))
x_alien = 70
y_alien = 100

#2 에일리언 그룹 위치 
alien_pos = [
    (70+50*0,100+70*0), (70+50*1,100+70*0), (70+50*2,100+70*0), (70+50*3,100+70*0), 
    (70+50*0,100+70*1), (70+50*1,100+70*1), (70+50*2,100+70*1), (70+50*3,100+70*1),
    (70+50*0,100+70*2), (70+50*1,100+70*2), (70+50*2,100+70*2), (70+50*3,100+70*2),
]

running = True
while running:

    dt = clock.tick(30)

    #1) 이벤트 처리(키보드, 마우스 등)

    #2) 게임 캐릭터 위치 정의

    #3) 충돌 처리

    #4) 화면에 그리기
    screen.fill((0,0,0)) # 화면을 매 프레임마다 새로 지워야 함! -> 이전 프레임의 그림을 지우는 기능
    screen.blit(image, (x,y))
    
    # screen.blit(image_alien, (x_alien,y_alien)) #1 에일리언 1개 출력
    for pos in alien_pos:                         #2 에일리언 그룹 출력
        screen.blit(image_alien, pos)
       

    py.display.update()

py.quit()