import pygame


class Player:
    def __init__(self,window,input):
        self.window = window
        self.Input = input
        self.position = pygame.Vector2(0,0)
        self.height = 64
        self.width = 32
        self.speed = 300
        self.rect = pygame.Surface((self.width,self.height))
        self.rect.fill((255,0,0))

    def update(self,delta_time):
        self.Input.update()
        if self.Input.is_pressed(pygame.K_w):
            self.position.y -= self.speed * delta_time
        if self.Input.is_pressed(pygame.K_s):
            self.position.y += self.speed * delta_time
        if self.Input.is_pressed(pygame.K_a):
           self.position.x -= self.speed * delta_time
        if self.Input.is_pressed(pygame.K_d):
            self.position.x += self.speed * delta_time

    def draw(self):
        self.window.get_surface().blit(self.rect, self.position)
    
    

    