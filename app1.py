import pygame

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("mp3 player project")
i = pygame.image.load("logo.png")

#album covers below

imageone = pygame.image.load("i talk to the wind.jpg"), (400,300)
imagetwo = pygame.image.load("supertwister.jpg"), (400, 300)
imagethree = pygame.image.load("tom sawyer.jpg"), (400, 300)

screen.blit(i, (10, 10))
pygame.display.flip()

count = 0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

#pygame.image.load("supertwister")
#pygame.mixer.music.load(filename = )