class Settings:
    def __init__(self,window,window_settings,Button,ChoiceButton) -> None:
        self.window = window
        self.window_settings = window_settings

        self.buttons = []
        self.fps = Button(self.window,(128,100),f'FPS:{self.window_settings['fps']}')
        self.controls = Button(self.window,(128,160),'Controls')
        self.resolution = Button(self.window,(128,220),'Resolution')
        self.graphics = Button (self.window,(128,280),'Graphics')
        self.done = Button(self.window,(128,340),'Done!')

        #Append To List
        self.buttons.append(self.fps)
        self.buttons.append(self.controls)
        self.buttons.append(self.resolution)
        self.buttons.append(self.graphics)
        self.buttons.append(self.done)

    def update(self,mouse_pos,mouse_inputs):
        for button in self.buttons:
            if button.update(mouse_pos,mouse_inputs):
                if button == self.fps:
                    print('fps button')
                elif button == self.controls:
                     print('controls')
                elif button == self.resolution:
                    print('resolution button')
                elif button == self.graphics:
                    print('graphics button')
                elif button == self.done:
                    return 'menu'

    def draw(self):
        for button in self.buttons:
            button.draw()