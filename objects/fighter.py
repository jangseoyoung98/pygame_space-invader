#클래스(2) main -> 파일로 따로 정리하기
import pygame as py
from constants import *

class Fighter:
    def __init__(self):
        image = py.image.load("assets/images/fighter.png")
        self.image = py.transform.scale(image, (image.get_width()*2, image.get_height()*2))
        self.x = SCREEN_WIDTH/2 - image.get_width()/2
        self.y = SCREEN_HEIGHT - image.get_height() - 10 # 마진 10
        self.speed = 100
        self.direction = 0

    def update(self, dt):
        self.x = self.x + self.speed * self.direction * dt

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
