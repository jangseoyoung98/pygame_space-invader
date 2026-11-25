import pygame as py
from constants import *
from objects.object import Object

class Alien(Object):
    should_change_direction_x = False

    def __init__(self):
        super().__init__("assets/images/alien1.png")
        self.speed = 100
        self.direction_x = 1 # 시작부터 오른쪽으로 이동해야 하기 때문에!

    def update(self, dt):
        super().update(dt)

        #화면에 부딪히면 한 칸 아래로 내려가도록 만듦
        right = self.x + self.image.get_width()
        if SCREEN_WIDTH <= right: # 오른쪽
            Alien.should_change_direction_x = True
        elif self.x <= 0: # 왼쪽
            Alien.should_change_direction_x = True
