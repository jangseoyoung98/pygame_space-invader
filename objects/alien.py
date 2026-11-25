#클래스(3) -> fighter를 alien으로 복붙하기 + 다른 부분만 남기기
import pygame as py

class Alien:
    def __init__(self):
        image = py.image.load("assets/images/alien1.png")
        self.image = py.transform.scale(image, (image.get_width()*2, image.get_height()*2))
        self.x = 0
        self.y = 0

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
