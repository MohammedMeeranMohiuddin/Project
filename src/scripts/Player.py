import pygame


class Player:
    def __init__(self,window,input):
        self.window = window
        self.Input = input
        self.position = pygame.Vector2(0,0)
        self.movement = pygame.Vector2(0,0)
        self.height = 64
        self.width = 32
        self.speed = 300
        self.rect = pygame.Surface((self.width,self.height))
        self.rect.fill((255,0,0))

    def update(self, delta_time):
        self.Input.update()

        self.movement = pygame.Vector2(0, 0)

        if self.Input.is_pressed(pygame.K_w):
            self.movement.y -= 1
        if self.Input.is_pressed(pygame.K_s):
            self.movement.y += 1
        if self.Input.is_pressed(pygame.K_a):
            self.movement.x -= 1
        if self.Input.is_pressed(pygame.K_d):
            self.movement.x += 1

        if self.movement.length() > 0:
            self.movement = self.movement.normalize()

        self.position += self.movement * self.speed * delta_time
        

    def draw(self):
        self.window.get_surface().blit(self.rect, self.position)
    
    

    