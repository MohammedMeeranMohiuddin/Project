import pygame


class Button:
    def __init__(self,window,position) -> None:
        self.window = window.get_surface()
        self.normal = pygame.Surface((256,64))# Test button Image
        self.hover = pygame.Surface((256,64))
        self.pressed = pygame.Surface((256,64))
        self.pressed.fill('white')
        self.hover.fill('blue')
        self.normal.fill('red')
        self.rect = self.normal.get_rect()
        self.rect.center = position

        #bools
        self.is_hovering = False
        self.is_pressed = False

        
    def draw(self):
        if self.is_pressed:
            self.window.blit(self.pressed, self.rect)
        elif self.is_hovering:
            self.window.blit(self.hover, self.rect)
        else:
            self.window.blit(self.normal, self.rect)

    def update(self,mouse_pos,mouse_inputs):
        self.is_hovering = self.rect.collidepoint(mouse_pos)

        self.is_pressed = self.is_hovering and mouse_inputs[0]
        
        