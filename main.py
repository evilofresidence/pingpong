from os import path
from random import randint
from turtle import speed, update

from pygame import *

window_width = 700
window_height = 500
window = display.set_mode((window_width, window_height))
display.set_caption("Bing Bong")

class gamesprite(sprite.Sprite):
    def __init__(self, x, y, width, height, path):
        super().__init__()
        self.width = width
        self.height = height
        self.image = transform.scale(
            image.load(path), (width, height))

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class playercharacter(gamesprite):
    def __init__(self, x, y, width, height, path):
        super().__init__(x, y, width, height, path)

    def updateleft(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= speed
        if keys[K_s] and self.rect.y + self.height < window_height:
            self.rect.y += speed

    def updateright(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= speed
        if keys[K_DOWN] and self.rect.y + self.height < window_height:
            self.rect.y += speed

bullets_group = sprite.Group()
#Load & Play the BGM
# mixer.init()
# mixer.music.load("space.ogg")
# mixer.music.play()

# background = gamesprite(0, 0, window_width, window_height, "galaxy.jpg")
player1 = playercharacter(50, 200, 25, 80, "asset/racket.png")
player2 = playercharacter(window_width - 75, 200, 25, 80, "asset/racket.png")
font.init()
font1 = font.SysFont("Times New Roman", 36)

clock = time.Clock()
FPS = 60


is_running = True
is_playing = True
while is_running:
    for e in event.get():
        if e.type == QUIT:
            is_running = False

    if is_playing:
        window.fill((48, 64, 46))
        player1.reset()
        player1.updateleft()
        player2.reset()
        player2.updateright()



    display.update()
    clock.tick(FPS)