import pygame  # pyright: ignore[reportMissingImports]


class Main:
    def __init__(self):
        pygame.init()
        self.window_attr = {
            "width" : 800,
            "height" : 600
        }
        self.window = pygame.Window("NexCore v0.1",(self.window_attr["width"], self.window_attr["height"]))
        self.running = True

    def run(self) -> None:
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    pygame.quit()


game = Main()
game.run()
