import pygame


class Settings:
    def __init__(self, window, window_settings, Button, Selector) -> None:
        self.window = window
        self.window_settings = window_settings

        # Load Font
        font_base = 'Assets/Fonts'
        self.font = pygame.font.Font(f'{font_base}/Rajdhani.ttf', size=40)
        self.settings_font = self.font.render('Settings', True, (229, 231, 235))
        self.settings_font_rect = self.settings_font.get_rect(topleft=(202, 40))

        # Load Panel
        self.panel = pygame.image.load('Assets/Panel.png')
        self.panel_rect = self.panel.get_rect(topleft=(56, 30))

        # Load Icon
        icons_base = 'Assets/Icons'
        self.icon = pygame.image.load(f'{icons_base}/Settings.png')
        self.icon_rect = self.icon.get_rect(topleft=(165, 44))

        # Scroll settings
        self.offset_y = 0
        self.scroll_speed = 20

        # States
        self.state = 'fps'  # States = FPS , Controls , Resolution , Graphics

        self.done = Button(self.window, (400, 515), 'center', 'Done!')

        # Append To List
        self.buttons = []
        self.buttons.append(self.done)

        # Choices For Buttons
        self.fps_choices = ['30', '60', '90', '120', '144', '240']
        self.music = ['On', 'Off']
        self.resolution_choices = [
            '800 x 600',
            '1280 x 720',
            '1366 x 768',
            '1920 x 1080',
            '2560 x 1440',
            '2560 x 1600',
            '3840 x 2160',
        ]
        self.graphics_choices = ['Potato', 'Low', 'Medium', 'Standard', 'Ultra', 'Max']

        #Selectors
        self.fps = Selector(self.window, 'Fps', 520, 130, self.fps_choices)
        self.controls = Selector(self.window, 'Music', 520, 220, self.music)
        self.resolution = Selector(self.window, 'Resolution', 520, 310, self.resolution_choices)
        self.resolution.button.set_size(34)
        self.graphics = Selector(self.window, 'Graphics', 520, 400, self.graphics_choices)
        self.selectors = (self.fps, self.controls, self.resolution, self.graphics)

    def update(self, events, mouse_pos, mouse_inputs):
        for event in events:
            if event.type == pygame.MOUSEWHEEL:
                self.offset_y += event.y * self.scroll_speed

        for button in self.buttons:
            if button.update(mouse_pos, mouse_inputs):  # noqa: SIM102
                if button == self.done:
                    return 'menu'

        for selector in self.selectors:
            selector.update(mouse_pos, mouse_inputs)

    def draw(self):
        window = self.window.get_surface()
        window.blit(self.panel, self.panel_rect)
        window.blit(self.settings_font, self.settings_font_rect)
        
        window.blit(self.icon, self.icon_rect)
        self.done.draw()
        for selector in self.selectors:
            selector.draw()
