def trees(trees, height):
    incmax = 1
    countone = 1
    decmax = 1
    counttwo = 1
    for i in range(trees-1):
        if height[i+1] > height[i]:
            countone += 1
            if incmax < countone:
                incmax = countone
            counttwo = 1
        elif height[i] > height[i+1]:
            counttwo += 1
            if decmax < counttwo:
                decmax = counttwo
            countone = 1
    print(incmax)
    print(decmax)
trees(4, [1, 3, 4 ,2])
trees(10, [2, 1, 4, 6, 8, 2, 9, 5, 2, 3])

import pygame

