import pygame


class Player:
    def __init__(self,window):
        self.window = window
        self.Input = None
        self.position = pygame.Vector2(0,0)
        self.movement = pygame.Vector2(0,0)
        self.height = 64
        self.width = 32
        self.speed = 300
        self.sprite = pygame.Surface((self.width,self.height))
        self.rect = self.sprite.get_rect()
        self.sprite.fill((255,0,0))

    def update(self, input ,  delta_time,entities):
        self.Input = input

        self.movement = pygame.Vector2(0, 0)

        if self.Input.is_pressed("W"):
            self.movement.y -= 1
        if self.Input.is_pressed("S"):
            self.movement.y += 1
        if self.Input.is_pressed("A"):
            self.movement.x -= 1
        if self.Input.is_pressed("D"):
            self.movement.x += 1
        if self.movement.length() > 0:
            self.movement = self.movement.normalize()

        self.position.x += self.movement.x * self.speed * delta_time
        self.rect.x = self.position.x
        self.check_collisions(entities,"horizontal")

        self.position.y += self.movement.y * self.speed * delta_time
        self.rect.y = self.position.y
        self.check_collisions(entities,"vertical")


        self.position.x = max(0, min(self.position.x, 800 - self.width))
        self.position.y = max(0, min(self.position.y, 600 - self.height))

        self.rect.topleft = self.position

        

    def draw(self):
        self.window.get_surface().blit(self.sprite, self.rect)

    def check_collisions(self, entities: list, ctype="both"):
        for entity in entities:
            if self.rect.colliderect(entity.rect):
                if ctype in ("both", "horizontal"):
                    if self.movement.x > 0:
                        self.rect.right = entity.rect.left
                    elif self.movement.x < 0:
                        self.rect.left = entity.rect.right
                            
                if ctype in ("both", "vertical"):
                    if self.movement.y > 0:
                        self.rect.bottom = entity.rect.top
                    elif self.movement.y < 0:
                            self.rect.top = entity.rect.bottom
                            
                self.position = pygame.Vector2(self.rect.topleft)
    

    