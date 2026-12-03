import pygame


class Game:
    def __init__(self,window,window_settings,Button,Player,Entity) -> None:
        self.window = window
        self.window_settings = window_settings
        self.font = pygame.font.SysFont("arial" , 56 , False , True)

        #state:
        self.state = 'playing' # states = Playing & Paused

        #Debug
        self.debugging = False

        #Player;
        self.player = Player(self.window)
        
        #Pause Overlay(Temp);
        self.pause_overlay = pygame.Surface((self.window_settings["width"],self.window_settings["height"]))
        self.pause_overlay_rect = self.pause_overlay.get_rect()
        self.pause_overlay_rect.center = (400,300)
        self.pause_overlay.fill((0,0,0))
        self.pause_overlay.set_alpha(100)

        #Pause Menu Buttons
        self.buttons = []
        self.resume = Button(self.window,(400,200),'center','Resume')
        self.save = Button(self.window,(400,300),'center','Save')
        self.back = Button(self.window,(400,400),'center','Back To Menu')

        #Append
        self.buttons.append(self.resume)
        self.buttons.append(self.save)
        self.buttons.append(self.back)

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
        

    def update(self, input, mouse_pos, mouse_inputs, dt, events):
        self.handle_events(events)
        if self.state == 'playing':
            self.player.update(input,dt,self.entities)
            for entity in self.entities:
                entity.update()
        if self.state == 'paused':
            for button in self.buttons:
                if button.update(mouse_pos,mouse_inputs):
                    if button == self.resume:
                        self.state = 'playing'
                    elif button == self.back:
                        return 'menu'
                    elif button == self.save:
                        print("Saved!")


    def draw(self):
        self.player.draw()
        for entity in self.entities:
            entity.draw()
        if self.state == 'paused':
            surface = self.window.get_surface()
            surface.blit(self.pause_overlay,self.pause_overlay_rect)
            for button in self.buttons:
                button.draw()
        if self.debugging:
            self.debug()

    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    if self.state == 'playing':
                        self.state = 'paused'
                    else:
                        self.state = 'playing'
                elif event.key == pygame.K_F2:
                    if self.debugging == False:
                        self.debugging = True
                    else:
                        self.debugging = False

    def debug(self):
        window = self.window.get_surface()
        pygame.draw.rect(window,(0,0,255),self.player.rect,2)
        for entity in self.entities:
            pygame.draw.rect(window,(0,0,255),entity.rect,2)