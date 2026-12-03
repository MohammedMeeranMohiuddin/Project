import pygame

from Scripts.Button import Button


class ChoiceButton:
    def __init__(self, window, button_names:list) -> None:
        self.window = window
        self.img = pygame.Surface((570,600))
        self.img.fill('cyan')
        self.rect = self.img.get_rect()
        self.rect.center = (600,300)

        #Buttons        
        self.buttons = []

        for button_name in button_names:
            button = Button(self.window, (self.rect.centerx, self.rect.centery),'', button_name)
            self.buttons.append(button)

        spacing = 10
        if self.buttons:
            button_height = self.buttons[0].rect.height
            group_height = len(self.buttons) * button_height + (len(self.buttons) - 1) * spacing
            first_y = self.rect.centery - group_height // 2 + button_height // 2

            for i, button in enumerate(self.buttons):
                position = (self.rect.centerx, first_y + i * (button_height + spacing))
                button.rect.center = position
                button.text_rect.center = position

    def draw(self):
        self.window.get_surface().blit(self.img,self.rect)
        for button in self.buttons:
            button.draw()

    def update(self,mouse_pos,mouse_inputs):
        for button in self.buttons:
            button.update(mouse_pos,mouse_inputs)
    