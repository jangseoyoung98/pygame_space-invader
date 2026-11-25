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
        self.direction = 0

    def update(self, dt):
        # self.x = self.x + self.speed * self.direction * dt  # (1) move 전
        self.move(self.speed*self.direction*dt,0)             # (2) move 후 

    def move(self, dt_x, dt_y):
        self.x += dt_x
        self.y += dt_y

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
