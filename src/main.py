import pygame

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
            "fps" : 60
        }
        self.window = pygame.Window("NexCore v0.5.6",(self.window_settings["width"], self.window_settings["height"]),)
        self.running = True
        self.clock = pygame.time.Clock()

        #Input
        self.input = InputHandler()

        #Player;
        self.player = Player(self.window,self.input)

        #Debug;
        self.is_debugging = False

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

        self.input.update()
        self.player.update(self.delta_time,self.entities)
        for entity in self.entities:
            entity.update() 

        #Quit;
        if self.input.is_pressed("escape"):
            self.running = False

        


    def draw(self) -> None:
        '''Draws The Actual Game Entitles etc.. & Also Draws The Debug Boxes As debug func is integrated in it'''
        self.window.get_surface().fill((70, 85, 99))

        #Draw Entities.
        self.player.draw()
        for entity in self.entities:
            entity.draw() 

        #Draw Debug.
        if self.is_debugging :
            self.debug()
        self.window.flip()


    def debug(self):
        '''Draws The Debug Boxes For Debugging'''
        surface = self.window.get_surface()

        pygame.draw.rect(surface, (0, 255, 0), self.player.rect, 2)

        for entity in self.entities:
            pygame.draw.rect(surface, (255, 255, 0), entity.rect, 2)
            

    def run(self) -> None:
        '''Runs The Game As It Is The Main Func To Run The Game'''

        while self.running:
            self.delta_time = self.clock.tick(self.window_settings["fps"])/1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_F1:
                        self.is_debugging = not self.is_debugging
                    else:
                        pass

            #Update;
            self.update()

            #Draw
            self.draw()

        pygame.quit()


game = Main()
game.run()
