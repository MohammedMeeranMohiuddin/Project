import pygame


class Settings:
    def __init__(self,window,window_settings,Button,ChoiceButton) -> None:
        self.window = window
        self.window_settings = window_settings

        #Load Font
        font_base = 'Assets/Fonts'
        self.font = pygame.font.Font(f'{font_base}/Rajdhani.ttf', size = 40)
        self.settings_font = self.font.render('Settings',True,(229, 231, 235))
        self.settings_font_rect = self.settings_font.get_rect().topleft = (40,0)

        #Load Panel
        self.panel = pygame.image.load('Assets/Panel.png')
        self.panel_rect = self.panel.get_rect().topleft = (56,30)

        #Load Icon
        icons_base = 'Assets/Icons'
        self.icon = pygame.image.load(f'{icons_base}/Settings.png')
        self.icon_rect = self.icon.get_rect().topleft = (10,10)

        #States.
        self.state = 'fps' # States = FPS , Controls , Resolution , Graphics

        self.done = Button(self.window,(0,500),'','Done!')

        #Append To List
        self.buttons = []
        self.buttons.append(self.done)

        #Choices For Buttons
        self.fps_choices = ['30','60','90','120','144','240']
        self.controls_choices = ['Coming','Soon','...']
        self.resolution_choices = [
            '800 x 600',
            '1280 x 720',
            '1366 x 768',
            '1920 x 1080',
            '2560 x 1440',
            '2560 x 1600',
            '3840 x 2160',
        ]
        self.graphics_choices = ['Potato','Low','Medium','Standard','Ultra','Max']


        #Choice Buttons
        self.fps_choice = ChoiceButton(self.window,self.fps_choices)
        self.controls_choice = ChoiceButton(self.window,self.controls_choices)
        self.resolution_choice = ChoiceButton(self.window,self.resolution_choices)
        self.graphics_choice = ChoiceButton(self.window,self.graphics_choices)


    def update(self,mouse_pos,mouse_inputs):
        for button in self.buttons:
            if button.update(mouse_pos,mouse_inputs):
                if button == self.done:
                    return 'menu'
            else :
                pass

    def draw(self):
        window = self.window.get_surface()
        window.blit(self.panel,self.panel_rect)
        window.blit(self.settings_font,self.settings_font_rect)
        window.blit(self.icon,self.icon_rect)
        
            