import pygame
pygame.init()
# width = 600
# height = 600
screen = pygame.display.set_mode((600,600))
screen.fill((255,255,255))
blue = (0,0,255)
red = (255,0,0)
pygame.display.update()


class Circle ():
    def __init__(self,color,pos,radius,width):
        self.circle_color = color
        self.circle_pos = pos
        self.circle_radius = radius
        self.circle_width = width
        self.circle_surface = screen

    def draw(self):
        self.Draw_Circle = pygame.draw.circle(self.circle_surface, self.circle_color, self.circle_pos, self.circle_radius, self.circle_width)

bcircle=Circle(blue,(250,300),25,0)
rcircle=Circle(red,(350,300),25,0)

bcircle.draw()
rcircle.draw()

pygame.display.update()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
