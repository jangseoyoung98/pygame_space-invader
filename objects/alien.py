import pygame as py
from constants import *

class Alien:
    should_change_direction = False

    def __init__(self):
        image = py.image.load("assets/images/alien1.png")
        self.image = py.transform.scale(image, (image.get_width()*2, image.get_height()*2))
        self.x = 0
        self.y = 0
        self.speed = 100
        self.direction = 1 # 시작부터 오른쪽으로 이동해야 하기 때문에!

    def update(self, dt):
        self.x = self.x + self.speed * self.direction * dt

        #화면에 부딪히면 한 칸 아래로 내려가도록 만듦
        right = self.x + self.image.get_width()
        if SCREEN_WIDTH <= right: # 오른쪽
            Alien.should_change_direction = True
        elif self.x <= 0: # 왼쪽
            Alien.should_change_direction = True

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
