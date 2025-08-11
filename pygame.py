import random
import pygame


class Button():
    def __init__(self, x, y , pox , width ,height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.pos = pox

    def clicked(self , pos):
        self.pos = pygame.get_pos()
        if self.pos[0] > self.x and self.pos[0] < self.x + self.width:
            if self.pos[0] >self.x and self.pos[0] < self.y + self.height:

                return True

        return False
    class Rpsgame():
        def __init__(self):
            pygame.init()

            self.screen = pygame.display.set_mode((960, 640))
            pygame.display.set_caption("RPS Smasher")


            self.bg = pygame.image.load("background.jpg")
            self.r_btn =pygame.image.load ("r_button.png").convert_alpha()
            self.p.btn =pygame.image.load("p_button.png").convert_alpha()
            self.s_btn =pygame.image.load("s_button.png").convert_alpha()


            self.choose_rock =pygame.image.load("rock.png").convert_alpha()
            self.choose_paper =pygame.image.load("paper.png").convert_alpha()
            self.choose_scissors =pygame.image.load("scissors.png").convert_alpha()

            self.screen.blit(self.bg, (0, 0)
            self.screen.blit(self.r_bg, (20, 500)
            self.screen.blit(self.p_bg, (330, 500)
            self.screen.blit(self.s_bg, (640, 500)

            self.rock_btn = Button(30, 520, (30, 520), 300, 140)
            self.paper_btn = Button(340, 520, (340, 520), 300, 140)
            self.scissors_btn = Button(640, 520, (640, 520), 300, 140)

            self.font = pygame.font.Font(('splatch.ttf'), 90)
            self.text = self.render(f" ", True, (255, 255, 255))

            self.pl_score = 0
            self.pc_score = 0

            def player(self):
                if self.rock_btn.clicked(30):
                    



