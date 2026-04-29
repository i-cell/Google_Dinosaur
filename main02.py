import pygame
import time
pygame.init()
clock = pygame.time.Clock()
SCREEN = pygame.display.set_mode((900,300))

image_list = []
b = 0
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
        self.rect.x -= 2
        if self.rect.x <= -900:
            self.rect.x = 900
        SCREEN.blit(self.image, self.rect)


class Dinosaur:
    def __init__(self):

        for i in range(1, 7): # 将恐龙图片读入到列表当中
            self.image = pygame.image.load("dino/dino_run%s.png" % str(i))
            self.rect = self.image.get_rect(center = (30,265))
            image_list.append(self.image)
    def draw(self):
        global b
        if b >= 6:
            b = 0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.KEYDOWN: # 如果按下空格键
                if event.key == pygame.K_SPACE:
                    for i in range(100):
                        self.rect.y -= 1 # 当前恐龙往上跳一下，跳一百次
                        print(self.rect.y)
                        SCREEN.fill((255, 255, 255)) # 每次跳填充一下背景
                        way.draw() # 绘制路1
                        way1.draw() # 绘制路2
                        SCREEN.blit(image_list[b], self.rect) # 绘制角色
                        pygame.display.update() # 更新
                        clock.tick(60)
                    for i in range(100): # 然后他需要再落下
                        self.rect.y += 1 #
                        print(self.rect.y)
                        SCREEN.fill((255, 255, 255))# 填充背景
                        way.draw() # 绘制路
                        way1.draw() # 绘制路
                        SCREEN.blit(image_list[b], self.rect)
                        pygame.display.update()
                        clock.tick(60)
        print(1111111111111)
        SCREEN.blit(image_list[b], self.rect)
        b += 1 # 每次将图片的索引加1，达到切换图片的效果


way = Way()
way1 = Way(True)

din = Dinosaur()
while True:
    SCREEN.fill((255,255,255))
    way.draw()
    way1.draw()

    din.draw()
    pygame.display.update()
    clock.tick(60)