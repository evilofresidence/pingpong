from os import path
from random import randint
from turtle import speed, update

from pygame import *

window_width = 800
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
    def __init__(self, x, y, width, height, path, speed):
        super().__init__(x, y, width, height, path)
        self.speed = speed
        self.score = 0

    def updateleft(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y + self.height < window_height:
            self.rect.y += self.speed

    def updateright(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y + self.height < window_height:
            self.rect.y += self.speed

bullets_group = sprite.Group()
#Load & Play the BGM
# mixer.init()
# mixer.music.load("space.ogg")
# mixer.music.play()

# background = gamesprite(0, 0, window_width, window_height, "galaxy.jpg")
player1 = playercharacter(50, 200, 25, 80, "asset/racket.png", 5)
player2 = playercharacter(window_width - 75, 200, 25, 80, "asset/racket.png", 5)
ball = gamesprite(window_width // 2 - 15, window_height // 2 - 15, 30, 30, "asset/tenis_ball.png")
font.init()
font1 = font.SysFont("Times New Roman", 36)

clock = time.Clock()
FPS = 60

speedx = 5
speedy = 5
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
        ball.reset()
        ball.rect.x += speedx
        ball.rect.y += speedy
        if ball.rect.y <= 0 or ball.rect.y >= window_height - ball.height:
            speedy *= -1
        if ball.rect.colliderect(player1.rect) or ball.rect.colliderect(player2.rect):
            speedx *= -1
        if ball.rect.x <= 0:
            ball.rect.x = window_width // 2 - 15
            ball.rect.y = window_height // 2 - 15
            player2.score += 1
        if ball.rect.right >= window_width:
            ball.rect.x = window_width // 2 - 15
            ball.rect.y = window_height // 2 - 15
            player1.score += 1
        score_text = font1.render(f"{player1.score} : {player2.score}", True, (255, 255, 255))
        window.blit(score_text, (window_width // 2 - score_text.get_width() // 2, 20))
        if player1.score >= 5:
            is_playing = False
            winner_text = font1.render("Player 1 Wins!", True, (255, 255, 255))
            window.blit(winner_text, (window_width // 2 - winner_text.get_width() // 2, window_height // 2 - winner_text.get_height() // 2))
        if player2.score >= 5:
            is_playing = False
            winner_text = font1.render("Player 2 Wins!", True, (255, 255, 255))
            window.blit(winner_text, (window_width // 2 - winner_text.get_width() // 2, window_height // 2 - winner_text.get_height() // 2))

    display.update()
    clock.tick(FPS)