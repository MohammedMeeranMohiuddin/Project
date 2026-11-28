import pygame

from Scripts.Button import Button


class ChoiceButton:
    def __init__(self, window, button_names:list) -> None:
        self.window = window
        self.img = pygame.Surface((680,600))
        self.img.fill('cyan')
        self.rect = self.img.get_rect()
        self.rect.center = (600,300)

        #Buttons        
        self.buttons = []
        self.button_pos = []
        for pos in range(len(button_names)):
            self.button_pos.append((self.rect.centerx, 150 + pos * 90))

        for i, button_name in enumerate(button_names):
            self.buttons.append(
                Button(self.window, self.button_pos[i], button_name))

        for x,button in enumerate(self.buttons):
            button.rect.center = (self.rect.centerx - 50,50 + x * 70)
            button.text_rect.center = (self.rect.centerx - 50,50 + x * 70)

    def draw(self):
        self.window.get_surface().blit(self.img,self.rect)
        for button in self.buttons:
            button.draw()

    def update(self,mouse_pos,mouse_inputs):
        for button in self.buttons:
            button.update(mouse_pos,mouse_inputs)
    