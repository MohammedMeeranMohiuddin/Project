import pygame


class Button:
    def __init__(self, window , position ,pos_place = 'topleft', text = "Button") -> None:
        self.window = window.get_surface()

        base_path = 'Assets/Button_States/'

        self.button_state = 'normal'

        self.state = {
            'normal' : pygame.image.load(f'{base_path}Normal.png'),
            'hover' : pygame.image.load(f'{base_path}Hover.png'),
            'pressed' : pygame.image.load(f'{base_path}Pressed.png'),
            'disabled' : pygame.image.load(f'{base_path}Disabled.png')
        }
        self.rect = self.state[self.button_state].get_rect() 
        if pos_place == 'center':
            self.rect.center = position
        else: 
            self.rect.topleft = position
        

        #bools
        self.is_hovering = False
        self.is_pressed = False
        self.is_clicked = False
        self.was_mouse_pressed = False
        self.started_inside = False

        #Text;
        size = 50
        if len(text) >= 10:
            size = 45

        self.font = pygame.font.SysFont('Arial',size,True,False)

        self.text = {
            'normal': self.font.render(text,True,(255,255,255)),
            'hover': self.font.render(text,True,(255,255,255)),
            'pressed' : self.font.render(text,True,(255,255,255)),
            'disabled' : self.font.render(text,True,(255,255,255))
        }
        
        self.text_rect = self.text[self.button_state].get_rect()
        self.text_rect.center = self.rect.center


    def draw(self):

        if self.is_pressed:
            self.window.blit(self.state['pressed'], self.rect)

        elif self.is_hovering:
            self.window.blit(self.state['hover'], self.rect)

        else:
            self.window.blit(self.state['normal'], self.rect)

        self.window.blit(self.text['normal'],self.text_rect)


    def update(self,mouse_pos,mouse_inputs):
        #Update Inputs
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

        if self.is_hovering:
            self.button_state = 'hover'
        if self.is_pressed:
            self.button_state = 'pressed'

        self.was_mouse_pressed = mouse_inputs[0]

        return self.is_clicked