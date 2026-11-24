import pygame


class Player:
    def __init__(self,window,input):
        self.window = window
        self.Input = input
        self.position = [0,0]
        self.height = 64
        self.width = 32
        self.speed = 300
        self.rect = pygame.Surface((self.width,self.height))
        self.rect.fill((255,0,0))

    def update(self,delta_time):
        self.Input.update()
        if self.Input.is_pressed(pygame.K_w):
            self.position[1] -= self.speed * delta_time
        if self.Input.is_pressed(pygame.K_s):
            self.position[1] += self.speed * delta_time
        if self.Input.is_pressed(pygame.K_a):
           self.position[0] -= self.speed * delta_time
        if self.Input.is_pressed(pygame.K_d):
            self.position[0] += self.speed * delta_time

    def draw(self):
        self.window.get_surface().blit(self.rect, (self.position[0],self.position[1]))
    
    

    