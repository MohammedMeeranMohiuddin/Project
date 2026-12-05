import pygame

from Scripts.AssetPaths import asset_path


class Button:
    def __init__(self, window , position ,pos_place = 'topleft', text = "Button") -> None:
        self.window = window.get_surface()

        self.button_state = 'normal'

        self.state = {
            'normal' : pygame.image.load(asset_path('button', 'Normal.png')),
            'hover' : pygame.image.load(asset_path('button', 'Hover.png')),
            'pressed' : pygame.image.load(asset_path('button', 'Pressed.png')),
            'disabled' : pygame.image.load(asset_path('button', 'Disabled.png'))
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
        self.label = text
        self.text_size = 45 if len(text) >= 10 else 50
        self.custom_text_size = False
        self._set_size(self.text_size)

    def change_text(self, text):
        self.label = text
        if self.custom_text_size:
            self._render_text()
        else:
            self._set_size(45 if len(text) >= 10 else 50)

    def set_size(self, size):
        if size <= 0:
            raise ValueError('Text size must be greater than zero.')

        self.custom_text_size = True
        self._set_size(size)

    def _set_size(self, size):
        self.text_size = size
        self.font = pygame.font.SysFont('Arial', size, True, False)
        self._render_text()

    def _render_text(self):
        self.text = {
            state: self.font.render(self.label, True, (255, 255, 255))
            for state in ('normal', 'hover', 'pressed', 'disabled')
        }
        self.text_rect = self.text[self.button_state].get_rect(center=self.rect.center)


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

class ArrowButton:
    def __init__(self,window,pos,side = 'left') -> None:
        self.window = window.get_surface()

        self.button_state = 'normal'

        self.state = {
            'normal' : pygame.image.load(asset_path('selector', f'normal_{side}.png')),
            'hover': pygame.image.load(asset_path('selector', f'hover_{side}.png')),
            'pressed' : pygame.image.load(asset_path('selector', f'pressed_{side}.png')),
        }

        self.rect = self.state[self.button_state].get_rect()
        self.rect.center = pos


        self.is_hovering = False
        self.is_pressed = False
        self.is_clicked = False
        self.was_mouse_pressed = False
        self.started_inside = False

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

    def draw(self):
        if self.is_pressed:
            self.window.blit(self.state['pressed'], self.rect)

        elif self.is_hovering:
            self.window.blit(self.state['hover'], self.rect)

        else:
            self.window.blit(self.state['normal'], self.rect)

