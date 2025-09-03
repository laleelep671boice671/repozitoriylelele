from pygame import *
from random import randint
mixer.init()
font.init()
font = font.SysFont("Arial", 50)

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 100))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

win_width = 700
win_height = 500


class Player(GameSprite):
    def update_ws(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 430:
            self.rect.y += self.speed

    def update_updown(self):
      keys = key.get_pressed()
      if keys[K_w] and self.rect.y > 5:
          self.rect.y -= self.speed
      if keys[K_s] and self.rect.y < 430:
          self.rect.y += self.speed



window = display.set_mode((700, 500))   
background = transform.scale(image.load("Background.png"), (700, 500))
player = Player("playerplatform.png", 5, 250, 7)
enemy = Player("playerplatform.png", 630, 250, 7)
display.set_caption("PingPong")
clock = time.Clock()
FPS = 60

game = True
while game:
  window.blit(background, (0, 0))
  player.update_ws()
  player.reset()
  enemy.update_updown()
  enemy.reset()

  for e in event.get():
    if e.type == QUIT: 
      game = False


  display.update()
  clock.tick(FPS)
