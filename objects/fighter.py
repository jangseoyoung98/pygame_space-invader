#클래스(2) main -> 파일로 따로 정리하기
import pygame as py

class Fighter:
    def __init__(self):
        image = py.image.load("assets/images/fighter.png")
        self.image = py.transform.scale(image, (image.get_width()*2, image.get_height()*2))
        self.x = 480/2 - image.get_width()/2
        self.y = 640 - image.get_height() - 10 # 마진 10

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
