import pygame

from Scripts.Button import Button
from Scripts.ChoiceButton import ChoiceButton
from Scripts.Entity import Entity
from Scripts.Input import InputHandler
from Scripts.Player import Player
from States.Game import Game
from States.Menu import Menu
from States.Settings import Settings


class Main:
    def __init__(self) -> None:
        '''Initializes The Base Game'''
        pygame.init()
        #Core Settings & Window Initialisation.
        self.window_settings = {
            "width" : 800,
            "height" : 600,
            "fps" : 60,
            "version" : "v0.5.8"
        }
        self.window = pygame.Window(f"Nexcore : {self.window_settings["version"]}",(self.window_settings["width"], self.window_settings["height"]),resizable=True)
        self.running = True
        self.clock = pygame.time.Clock()

        #States;
        self.state = "menu" # States = Menu,Play,Settings

        self.game_state = Game(self.window,self.window_settings,Player,Entity)
        self.menu_state = Menu(Button,self.window)
        self.settings_state = Settings(self.window,self.window_settings,Button)

        #Input
        self.input = InputHandler()

        #Test choice button.
        id = ['30','60','90','120','144','240']
        self.choice = ChoiceButton(self.window,id)

        #Debug;
        self.is_debugging = False


        #Fonts.
        self.font = pygame.font.SysFont("arial" , 56 , False , True)
        

    def update(self) -> None:
        '''Updates Inputs And Entities'''
        events = self.handle_events()
        self.input.update()
        if self.state == 'menu':
            result = self.menu_state.update(self.mouse_pos,self.mouse_inputs)
            if result == 'play':
                self.state = 'game'
            elif result == 'settings':
                self.state = 'settings'
            elif result == 'quit':
                self.running = False
        elif self.state == 'game':
            self.game_state.update(self.input,self.delta_time,events)
        elif self.state == 'settings':
            self.settings_state.update(self.mouse_pos,self.mouse_inputs)
            self.choice.update(self.mouse_pos,self.mouse_inputs)


    def draw(self) -> None:
        '''Draws The Actual Game Entitles etc.. & Also Draws The Debug Boxes As debug func is integrated in it'''
        self.window.get_surface().fill((70, 85, 99))

        if self.state == "menu":
            self.menu_state.draw()

        if self.state == "game" or self.state == "paused":
            self.game_state.draw()

        if self.state == 'settings':
            self.settings_state.draw()
            self.choice.draw()
            
            #Draw Debug.
            if self.is_debugging :
                self.debug()

        self.window.flip()

    def debug(self):
        pass

    def handle_events(self):
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F1:
                    self.is_debugging = not self.is_debugging
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
        return events
                
    def run(self) -> None:
        '''Runs The Game As It Is The Main Func To Run The Game'''

        while self.running:
            self.delta_time = self.clock.tick(self.window_settings["fps"]) / 1000 
            self.mouse_pos = pygame.mouse.get_pos()
            self.mouse_inputs = pygame.mouse.get_pressed()

            #Update;
            self.update()

            #Draw
            self.draw()

        pygame.quit()


game = Main()
game.run()
