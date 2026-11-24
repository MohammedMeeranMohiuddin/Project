import pygame  # pyright: ignore[reportMissingImports]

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
        self.window = pygame.Window("NexCore v0.1",(self.window_attr["width"], self.window_attr["height"]),)
        self.running = True
        self.clock = pygame.time.Clock()

        #Input
        self.input = InputHandler()

        #Player;
        self.player = Player(self.window,self.input)

    def update(self) -> None:
        self.player.update(self.delta_time)
        self.input.update()
        if self.input.is_pressed(pygame.K_ESCAPE):
            self.running = False



    def draw(self) -> None:
        self.window.get_surface().fill((70, 85, 99))
        self.player.draw()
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
