import pygame

from Scripts.AssetPaths import asset_path


class Menu:
    def __init__(self,Button,window) -> None:
        self.window = window

        #Load Logo
        self.logo = pygame.image.load(asset_path('Logo.png'))
        self.logo_rect = self.logo.get_rect().center = (-10,10)

        #Load BG.
        self.bg = pygame.image.load(asset_path('BackGround.png'))
        self.bg_rect = self.bg.get_rect().center = (-100,-200)

        #Menu Buttons:
        self.buttons = []
        button_x = 0
        self.play = Button(self.window,(button_x,200),'','Play')
        self.settings = Button(self.window,(button_x,300),'', 'Settings')
        self.quit = Button(self.window,(button_x,400),'','Quit')
        
        #Append To List
        self.buttons.append(self.play)
        self.buttons.append(self.settings)
        self.buttons.append(self.quit)

    def update(self,mouse_pos,mouse_inputs):
        for button in self.buttons:
            if button.update(mouse_pos,mouse_inputs):
                if button == self.play:
                    return 'play'
                if button == self.quit:
                    return 'quit'
                if button == self.settings:
                    return 'settings'
                    

    def draw(self):
        self.window.get_surface().blit(self.bg,self.bg_rect)
        #self.window.get_surface().blit(self.logo,self.logo_rect)
        for button in self.buttons:
            button.draw()