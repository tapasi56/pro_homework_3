import pygame
pygame.init()
screen = pygame.display.set_mode((600, 800))
blue = (0,0,250)
green = (0,250,0)

class Rectangle():
    def __init__(self,color,pos,length,width):
        self.rect_color = color
        self.rect_pos = pos
        self.rect_length = length
        self.rect_width = width
        self.rect_screen = screen
    
    def draw(self):
        self.draw_rect = pygame.draw.rectangle(self.rect_color ,self.rect_pos ,self.rect_length ,self.rect_width ,self.rect_screen )


brect = Rectangle(blue, (300,300), 25, 0)