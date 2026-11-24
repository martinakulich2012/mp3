#important things
#K_RIGHT               right arrow
#K_LEFT                left arrow
#K_1                   1
#K_2                   2
#K_3                   3 
#for keypresses use KEYDOWN and pygame.key.get_pressed()

import pygame

#caption
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("mp3 player project (hit 1, 2, 3, left, or right to start)")
i = pygame.image.load("logo.png")

#album covers and their scaled versions below
imageone = pygame.image.load("i talk to the wind.jpg")
imagetwo = pygame.image.load("supertwister.jpg")
imagethree = pygame.image.load("april showers.jpg")
imageone = pygame.transform.scale(imageone, (250, 250))
imagetwo = pygame.transform.scale(imagetwo, (250, 250))
imagethree = pygame.transform.scale(imagethree, (250, 250))

#activates the imported systems
pygame.mixer.init()
pygame.font.init()

count = 1

#text etc etc
textone = pygame.font.SysFont(None, 24)
textsurfaceone = textone.render("1: I Talk to the Wind", True, (255, 255, 255))
texttwo = pygame.font.SysFont(None, 24)
textsurfacetwo = texttwo.render("2: Supertwister", True, (255, 255, 255))
textthree = pygame.font.SysFont(None, 24)
textsurfacethree = textthree.render("3: April Showers", True, (255, 255, 255))
pygame.display.flip

screen.blit(textsurfaceone, (625, 10))
screen.blit(textsurfacetwo, (625, 30))
screen.blit(textsurfacethree, (625, 50))
pygame.display.flip

def one():
    global count
    print("SONG ONE PLAYING")
    screen.blit(imageone, (30, 30))
    pygame.display.flip()
    pygame.mixer.music.load("./King Crimson - I Talk To The Wind.mp3")
    pygame.mixer.music.play()
    count = 1

def two():
    global count
    print("SONG TWO PLAYING")
    screen.blit(imagetwo, (30, 30))
    pygame.display.flip()
    pygame.mixer.music.load("./Supertwister.mp3")
    pygame.mixer.music.play()
    count = 2

def three(): 
    global count
    print("SONG THREE PLAYING")
    screen.blit(imagethree, (30, 30))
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
                if count < 1:
                    count = 3
                if count == 1:
                    one()
                elif count == 2:
                    two()
                elif count == 3:
                    three()
            if keys[pygame.K_RIGHT]:
                print("NEXT SONG PLAYING")
                count += 1
                if count > 3:
                    count = 1
                if count == 1:
                    one()
                elif count == 2:
                    two()
                elif count == 3:
                    three()

            if keys[pygame.K_1]:
                one()
            if keys[pygame.K_2]:
                two()
            if keys[pygame.K_3]:
                three()