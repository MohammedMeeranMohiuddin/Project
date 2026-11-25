import pygame

from scripts.Entity import Entity
from scripts.Input import InputHandler
from scripts.Player import Player


class Main:
    def __init__(self) -> None:
        pygame.init()
        #Core Settings & Window Initialisation.
        self.window_attr = {
            "width" : 800,
            "height" : 600
        }
        self.window = pygame.Window("NexCore v0.5",(self.window_attr["width"], self.window_attr["height"]),)
        self.running = True
        self.clock = pygame.time.Clock()

        #Input
        self.input = InputHandler()

        #Player;
        self.player = Player(self.window,self.input)

        #Test Entity;
        # Test Room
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
        self.input.update()
        self.player.update(self.delta_time,self.entities)
        for entity in self.entities:
            entity.update() 

        #Quit;
        if self.input.is_pressed(pygame.K_ESCAPE):
            self.running = False



    def draw(self) -> None:
        self.window.get_surface().fill((70, 85, 99))
        self.player.draw()
        for entity in self.entities:
            entity.draw() 
        self.window.flip()
       

    def run(self) -> None:
        while self.running:
            self.delta_time = self.clock.tick(60)/1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            #Update;
            self.update()

            #Draw
            self.draw()

        pygame.quit()


game = Main()
game.run()
