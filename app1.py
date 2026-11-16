# important things
# K_RIGHT               right arrow
# K_LEFT                left arrow
# K_1                   1
# K_2                   2
# K_3                   3 
# for keypresses use KEYDOWN and pygame.key.get_pressed()

import pygame

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("mp3 player project")
i = pygame.image.load("logo.png")

#album covers and their scaled versions below
imageone = pygame.image.load("i talk to the wind.jpg")
imagetwo = pygame.image.load("supertwister.jpg")
imagethree = pygame.image.load("tom sawyer.jpg")
imageone = pygame.transform.scale(imageone, (200, 200))
imagetwo = pygame.transform.scale(imagetwo, (200, 200))
imagethree = pygame.transform.scale(imagethree, (200, 200))

#prints the images
screen.blit(imageone, (10, 10))

#lets the display be updated
#pygame.display.flip()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                print("LAST SONG PLAYING")
            if keys[pygame.K_RIGHT]:
                print("NEXT SONG PLAYING")
            if keys[pygame.K_1]:
                print("SONG ONE PLAYING")
            if keys[pygame.K_2]:
                print("SONG TWO PLAYING")
            if keys[pygame.K_3]:
                print("SONG THREE PLAYING")

#pygame.image.load("supertwister")
#pygame.mixer.music.load(filename = )