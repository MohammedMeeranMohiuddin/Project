class Settings:
    def __init__(self,window,window_settings,Button,ChoiceButton) -> None:
        self.window = window
        self.window_settings = window_settings

        #States.
        self.state = 'fps' # States = FPS , Controls , Resolution , Graphics

        self.buttons = []
        button_x = 0
        self.fps = Button(self.window,(button_x,100),'',f'FPS:{self.window_settings['fps']}')
        self.controls = Button(self.window,(button_x,200),'','Controls')
        self.resolution = Button(self.window,(button_x,300),'','Resolution')
        self.graphics = Button (self.window,(button_x,400),'','Graphics')
        self.done = Button(self.window,(button_x,500),'','Done!')

        #Append To List
        self.buttons.append(self.fps)
        self.buttons.append(self.controls)
        self.buttons.append(self.resolution)
        self.buttons.append(self.graphics)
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
                if button == self.fps:
                    self.state = 'fps'
                elif button == self.controls:
                    self.state = 'controls'
                elif button == self.resolution:
                    self.state = 'resolution'
                elif button == self.graphics:
                    self.state = 'graphics'
                elif button == self.done:
                    return 'menu'
        if self.state == 'fps':
            self.fps_choice.update(mouse_pos,mouse_inputs)
        
        elif self.state == 'controls':
            self.controls_choice.update(mouse_pos,mouse_inputs)
        
        elif self.state == 'resolution':
            self.resolution_choice.update(mouse_pos,mouse_inputs)
        
        elif self.state == 'graphics':
            self.graphics_choice.update(mouse_pos,mouse_inputs)

    def draw(self):
        for button in self.buttons:
            button.draw()
            
        if self.state == 'fps':
            self.fps_choice.draw()

        elif self.state == 'controls':
            self.controls_choice.draw()

        elif self.state == 'resolution':
            self.resolution_choice.draw()

        elif self.state == 'graphics':
            self.graphics_choice.draw()
        