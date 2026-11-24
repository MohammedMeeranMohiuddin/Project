import pygame


class Entity:
    def __init__(self,window,postion = (400,300),size = (64,32)):
        self.window = window
        self.sprite = pygame.Surface(size)
        self.rect = self.sprite.get_rect()
        self.rect.center  = postion
        self.sprite.fill((255,125,75))
    def draw(self):
        self.window.get_surface().blit(self.sprite,self.rect)

    def update(self):
        pass