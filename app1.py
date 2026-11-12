import pygame

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("mp3 player project")
pygame.display.set_icon(pygame.image.load("logo.png"))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

# pygame.image.load("supertwister")
#pygame.mixer.music.load(filename = )