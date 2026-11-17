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
imagethree = pygame.image.load("april showers.jpg")
imageone = pygame.transform.scale(imageone, (200, 200))
imagetwo = pygame.transform.scale(imagetwo, (200, 200))
imagethree = pygame.transform.scale(imagethree, (200, 200))

pygame.mixer.init()

count = 0

def one():
    print("SONG ONE PLAYING")
    screen.blit(imageone, (300, 200))
    pygame.display.flip()
    pygame.mixer.music.load("./King Crimson - I Talk To The Wind.mp3")
    pygame.mixer.music.play()
    count = 1

def two():
    print("SONG TWO PLAYING")
    screen.blit(imagetwo, (300, 200))
    pygame.display.flip()
    pygame.mixer.music.load("./Supertwister.mp3")
    pygame.mixer.music.play()
    count = 2

def three(): 
    print("SONG THREE PLAYING")
    screen.blit(imagethree, (300, 200))
    pygame.display.flip()
    pygame.mixer.music.load("./April Showers (Album Version).mp3")
    pygame.mixer.music.play()
    count = 3

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                print("LAST SONG PLAYING")
                count -= 1
            if keys[pygame.K_RIGHT]:
                print("NEXT SONG PLAYING")
                count += 1
            if keys[pygame.K_1]:
                one()
            if keys[pygame.K_2]:
                two()
            if keys[pygame.K_3]:
                three()