import pygame


class InputHandler:
    def __init__(self) -> None:
        self.keys_pressed = pygame.key.get_pressed()

    def update(self) -> None:
        self.keys_pressed = pygame.key.get_pressed()

    def is_pressed(self, key) -> bool:
        if len(key) > 1:
            key = f"K_{key.upper()}"
        else:
            key = f"K_{key.lower()}"
        return self.keys_pressed[getattr(pygame,key)]