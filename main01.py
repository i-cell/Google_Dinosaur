import pygame
pygame.init()
clock = pygame.time.Clock()
SCREEN = pygame.display.set_mode((900, 300))
class Way:
    def __init__(self, open=False):  # 定义开关，因为有两条路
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
        print(self.rect.x)
        if self.rect.x <= -900:
            self.rect.x = 900
        SCREEN.blit(self.image, self.rect)
way = Way()
way1 = Way(True)
while True:
    SCREEN.fill((255, 255, 255))
    way.draw()
    way1.draw()
    pygame.display.update()
    clock.tick(60)
