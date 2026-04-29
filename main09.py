import pygame
import time
import random
import time
pygame.init()
clock = pygame.time.Clock()
SCREEN = pygame.display.set_mode((900,300))

image_list = []
Cactus_list = []
number_list= []
b = 0
zaoxing = 0
sudu = 0
score = 0
picture = 0
color = (255,255,255)
game_open = 1
class Way:
    def __init__(self,open = False):
        if open:
            self.image = pygame.image.load('dino/ground.png')
            self.rect = self.image.get_rect()
            self.rect.y = 280
            self.rect.x = 900
        else:
            self.image = pygame.image.load('dino/ground.png')
            self.rect = self.image.get_rect()
            self.rect.y = 280
            self.rect.x = 0
    def draw(self):
        self.rect.x -= 4
        if self.rect.x <= -900:
            self.rect.x = 900
        SCREEN.blit(self.image, self.rect)


class Dinosaur(pygame.sprite.Sprite):
    def __init__(self):

        for i in range(1, 7):
            self.image = pygame.image.load("dino/dino_run%s.png" % str(i))
            self.rect = self.image.get_rect(left = 60, top = 250, width=30, height=30)
            image_list.append(self.image)



    def draw(self):
        global b
        global sudu
        if b >= 6:
            b = 0
        # for event in pygame.event.get():
        #     if event.type == pygame.QUIT:
        #         exit()

        if self.rect.y >= 240:
            sudu = 0
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        sudu = -20

                    if event.key == pygame.K_DOWN:
                        sudu = 10
        # 注意这段代码，你看他是每次减一，那就是第一次是-20，然后-19，-18，-17，-16
        else:
            sudu -= -1
        print(self.rect.y)
        self.rect.y += sudu

        SCREEN.blit(image_list[b], self.rect)
        b += 1





class Cactus():
    def __init__(self):

        for i in range(1, 10):
            self.image = pygame.image.load("dino/cactus%s.png" % str(i))
            self.rect = self.image.get_rect(left = 800, top = 250, width=30, height=30)
            Cactus_list.append(self.image)

    def move(self):
        global zaoxing
        global score
        global color
        self.rect.x -= 4
        if self.rect.x <= -20:
            score += 1
            self.rect.x = 900
            zaoxing =random.randint(1,8)


        if score >= 3:
            color = (random.randint(0, 255),random.randint(0, 255),random.randint(0, 255))
            score = 0

        SCREEN.blit(Cactus_list[zaoxing],self.rect)

    def event_watch(self):
        global game_open
        if self.rect.colliderect(din.rect):
               game =  GameOver()
               game.geameover_draw()
               pygame.display.update()


               game_open = 0
class GameOver:
    def __init__(self):
        self.image = pygame.image.load('dino/gameover.png')
        self.rect = self.image.get_rect(center = (500, 150))
    def geameover_draw(self):
        SCREEN.blit(self.image,self.rect)


class Number:

    def __init__(self):
        for i in range(0, 10):
            print(i)
            self.image = pygame.image.load("dino/num%s.png" % str(i))
            self.rect = self.image.get_rect(left = 300, top = 200, width=30, height=30)
            number_list.append(self.image)

    def draw(self):
        SCREEN.blit(number_list[picture], self.rect)


way = Way()
way1 = Way(True)

din = Dinosaur()

cactus = Cactus()
number = Number()
while True:
    if game_open == 1:
        SCREEN.fill(color)
        way.draw()
        way1.draw()

        din.draw()

        cactus.move()
        cactus.event_watch()
        number.draw()
        pygame.display.update()
        clock.tick(60)