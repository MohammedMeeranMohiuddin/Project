import pygame

from scripts.Button import Button
from scripts.Entity import Entity
from scripts.Input import InputHandler
from scripts.Player import Player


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
        self.state = "menu"

        #Input
        self.input = InputHandler()

        #Player;
        self.player = Player(self.window,self.input)

        #Button:
        self.Buttons = []
        self.play = Button(self.window,(128,250),'Play')
        self.settings = Button(self.window,(128,350), 'Settings')
        self.quit = Button(self.window,(128,450),'Quit')
        self.Buttons.append(self.play)
        self.Buttons.append(self.settings)
        self.Buttons.append(self.quit)


        #Debug;
        self.is_debugging = False


        #Fonts.
        self.font = pygame.font.SysFont("arial" , 56 , False , True)
        self.pause_text = self.font.render("Paused",True,(255,255,255))
        self.font_rect = self.pause_text.get_rect()
        self.font_rect.center = (400,300)

        #Pause Overlay(Temp);
        self.pause_overlay = pygame.Surface((self.window_settings["width"],self.window_settings["height"]))
        self.pause_overlay_rect = self.pause_overlay.get_rect()
        self.pause_overlay_rect.center = (400,300)
        self.pause_overlay.fill((0,0,0))
        self.pause_overlay.set_alpha(100)

        # NexCore Test Room
        self.entities = []

        wall_data = [
            # Outer walls
            ((60, 60), (300, 20)),
            ((440, 60), (300, 20)),
            ((60, 80), (20, 460)),
            ((740, 80), (20, 170)),
            ((740, 330), (20, 210)),
            ((80, 540), (660, 20)),

            # Internal walls
            ((220, 160), (20, 180)),
            ((240, 320), (180, 20)),
            ((500, 160), (20, 160)),

            # Furniture / obstacles
            ((580, 400), (80, 60)),
            ((350, 420), (100, 50)),
        ]

        for position, size in wall_data:
            self.entities.append(
                Entity(self.window, position, size)
            )
        

    def update(self) -> None:
        '''Updates Inputs And Entities'''


        self.handle_events()
        self.input.update()
        if self.state == "menu":
            for button in self.Buttons:
                if button.update(self.mouse_pos, self.mouse_inputs):

                    if button == self.play:
                        self.state = "game"

                    elif button == self.settings:
                        self.state = "settings"

                    elif button == self.quit:
                        self.running = False

        if self.state == 'settings':
            if self.quit.update(self.mouse_pos,self.mouse_inputs):
                self.running = False
            else : 
                pass
            
        if self.state == "game":
            self.player.update(self.delta_time,self.entities)
            for entity in self.entities:
                entity.update() 


    def draw(self) -> None:
        '''Draws The Actual Game Entitles etc.. & Also Draws The Debug Boxes As debug func is integrated in it'''
        self.window.get_surface().fill((70, 85, 99))

        if self.state == "menu":
            for button in self.Buttons:
                button.draw()
        

        if self.state == "game" or self.state == "paused":
            self.player.draw()
            for entity in self.entities:
                entity.draw() 

        if self.state == 'settings':
            self.quit.draw()
            
            #Draw Debug.
            if self.is_debugging :
                self.debug()
        if self.state == "paused":
            self.window.get_surface().blit(self.pause_overlay,self.pause_overlay_rect)
            self.window.get_surface().blit(self.pause_text,self.font_rect)
            

        self.window.flip()


    def debug(self):
        '''Draws The Debug Boxes For Debugging'''
        surface = self.window.get_surface()

        pygame.draw.rect(surface, (0, 255, 0), self.player.rect, 2)

        for entity in self.entities:
            pygame.draw.rect(surface, (255, 255, 0), entity.rect, 2)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F1:
                    self.is_debugging = not self.is_debugging
                elif event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_p and self.state == "menu":
                    self.state = "game"
                elif  event.key == pygame.K_p and self.state == "game":
                    self.state = "paused"
                elif event.key == pygame.K_p and self.state == "paused":
                    self.state = "game"
            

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
