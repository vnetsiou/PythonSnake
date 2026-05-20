import random

import settings


def createFoodSequence(rows, columns, blockedCells):
    foodRandom = random.Random(settings.foodSeed)
    sequence = []

    while len(sequence) < settings.foodSequenceLength:
        food = [foodRandom.randrange(0, rows), foodRandom.randrange(0, columns)]

        if food not in blockedCells:
            sequence.append(food)

    return sequence


def getFood(foodSequence, foodIndex):
    return foodSequence[foodIndex % len(foodSequence)]


def getNextFood(foodSequence, foodIndex, mysnake):
    foodIndex += 1
    nextFood = getFood(foodSequence, foodIndex)

    while nextFood in mysnake:
        foodIndex += 1
        nextFood = getFood(foodSequence, foodIndex)

    return nextFood, foodIndex
