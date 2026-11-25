# fighter.py 복붙 -> 공통되는 부분만 남기기
import pygame as py
from constants import *

class Object:
    def __init__(self, image_path):
        image = py.image.load(image_path)
        self.image = py.transform.scale(image, (image.get_width()*2, image.get_height()*2))
        self.x = 0
        self.y = 0
        self.speed = 200
        self.direction_x = 0    # (1) direction을 전부 direction_x로 변경
        self.direction_y = 0    # (2) direction_y 추가

    def update(self, dt):
        self.move(self.speed*self.direction_x*dt,
                  self.speed*self.direction_y*dt)             

    def move(self, dt_x, dt_y):
        self.x += dt_x
        self.y += dt_y

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
