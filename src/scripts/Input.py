import pygame  # pyright: ignore[reportMissingImports]


class InputHandler:
    def __init__(self) -> None:
        self.keys_pressed = pygame.key.get_pressed()

    def update(self) -> None:
        self.keys_pressed = pygame.key.get_pressed()

    def is_pressed(self, key) -> bool:
        return self.keys_pressed[key]