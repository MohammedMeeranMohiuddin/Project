class Menu:
    def __init__(self,Button,window) -> None:
        self.window = window
        #Menu Buttons:
        self.buttons = []
        self.play = Button(self.window,(128,250),'Play')
        self.settings = Button(self.window,(128,350), 'Settings')
        self.quit = Button(self.window,(128,450),'Quit')
        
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
        for button in self.buttons:
            button.draw()