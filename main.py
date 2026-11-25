import pygame as py
from objects.fighter import Fighter
from objects.alien import Alien


py.init()

screen_width = 480
screen_height = 640

py.key.set_repeat(500,500) #delay, interval 추가 (키 딜레이, 반복되는 것)
screen = py.display.set_mode((screen_width,screen_height))

py.display.set_caption("수능 피하기")

clock = py.time.Clock()

#클래스(1) fighter -> main에서 정리하기
# class Fighter:
#     def __init__(self):
#         image = py.image.load("assets/images/fighter.png")
#         self.image = py.transform.scale(image, (image.get_width()*2, image.get_height()*2))
#         self.x = screen_width/2 - image.get_width()/2
#         self.y = screen_height - image.get_height() - 10 # 마진 10

#     def draw(self, screen):
#         screen.blit(self.image, (self.x, self.y))

fighter = Fighter()

#클래스(4) alien 그룹 변경하기
aliens = []
for y in range(3):      # y: 0, 1, 2
    for x in range(4):  # x: 0, 1, 2, 3
        alien = Alien()
        aliens.append(alien)
        alien.x = 70 + 50 * x
        alien.y = 100 + 70 * y

# alien_pos = [
#     (70+50*0,100+70*0), (70+50*1,100+70*0), (70+50*2,100+70*0), (70+50*3,100+70*0), 
#     (70+50*0,100+70*1), (70+50*1,100+70*1), (70+50*2,100+70*1), (70+50*3,100+70*1),
#     (70+50*0,100+70*2), (70+50*1,100+70*2), (70+50*2,100+70*2), (70+50*3,100+70*2),
# ]

running = True
while running:

    dt = clock.tick(30)

    #1) 이벤트 처리(키보드, 마우스 등)

    #2) 게임 캐릭터 위치 정의

    #3) 충돌 처리

    #4) 화면에 그리기
    screen.fill((0,0,0))
    fighter.draw(screen)
    
    # for pos in alien_pos:                         
    #     screen.blit(image_alien, pos)
    for alien in aliens:
        alien.draw(screen)
       

    py.display.update()

py.quit()