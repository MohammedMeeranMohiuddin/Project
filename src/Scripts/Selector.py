import pygame

from Scripts.Button import ArrowButton, Button
from Scripts.AssetPaths import asset_path


class Selector:
    def __init__(self, window, name, pos_x, pos_y, button_options:list) -> None:
        self.window = window

        self.button_options = button_options
        self.index = 0

        #Buttons        
        self.button = Button(self.window,(pos_x,pos_y),'center',self.button_options[self.index])
        self.arrow_button_left = ArrowButton(self.window,(self.button.rect.left - 36,pos_y),'left')
        self.arrow_button_right = ArrowButton(self.window,(self.button.rect.right + 36,pos_y),'right')

        #Text
        self.font = pygame.font.Font(asset_path('font', 'Inter.ttf'),24)
        self.text = self.font.render(f'{name.upper()} : ',True,(154, 164, 178))
        self.text_rect = self.text.get_rect(midright=(pos_x - 240, pos_y))


    def draw(self):
        window = self.window.get_surface()

        window.blit(self.text,self.text_rect)
        self.button.draw()
        self.arrow_button_left.draw()
        self.arrow_button_right.draw()
        
    def update(self,mouse_pos,mouse_inputs):
        if self.arrow_button_left.update(mouse_pos,mouse_inputs) and self.index != 0:
            self.index -= 1
            self.button.change_text(self.button_options[self.index])

        if self.arrow_button_right.update(mouse_pos,mouse_inputs) and self.index < len(self.button_options) - 1:
            self.index += 1
            self.button.change_text(self.button_options[self.index])
        