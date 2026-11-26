import pygame


class Button:
    def __init__(self, window , position , text = "Button") -> None:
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
        self.is_clicked = False
        self.was_mouse_pressed = False
        self.started_inside = False

        #Text;
        size = 50
        if len(text) >= 11:
            size = 40
        self.font = pygame.font.SysFont('Arial',size,True,False)
        self.text = self.font.render(text,True,(255,255,255))
        self.text_rect = self.text.get_rect()
        self.text_rect.center = self.rect.center


        
    def draw(self):
        if self.is_pressed:
            self.window.blit(self.pressed, self.rect)
        elif self.is_hovering:
            self.window.blit(self.hover, self.rect)
        else:
            self.window.blit(self.normal, self.rect)
        self.window.blit(self.text,self.text_rect)

    def update(self,mouse_pos,mouse_inputs):
        self.is_hovering = self.rect.collidepoint(mouse_pos)
        self.is_pressed = self.is_hovering and mouse_inputs[0]

        self.is_clicked = False

        # Detect a new press
        if mouse_inputs[0] and not self.was_mouse_pressed:
            self.started_inside = self.is_hovering

        # Detect release
        if not mouse_inputs[0] and self.was_mouse_pressed:
            self.is_clicked = self.started_inside and self.is_hovering

        # Reset after release
        if not mouse_inputs[0]:
            self.started_inside = False

        self.was_mouse_pressed = mouse_inputs[0]

        return self.is_clicked