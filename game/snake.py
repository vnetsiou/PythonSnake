from utils.helpers import getNextHead


INITIAL_SNAKE = [[10, 10], [10, 9], [10, 8]]


def createSnake():
    return [cell.copy() for cell in INITIAL_SNAKE]


def moveSnake(mysnake, direction, grow=False):
    head = mysnake[0]
    newHead = getNextHead(head, direction)
    mysnake.insert(0, newHead)

    if not grow:
        mysnake.pop()

    return mysnake


def checkGameOver(mysnake, nextHead, grow=False):
    body = mysnake[1:]
    if not grow:
        body = body[:-1]

    return nextHead in body
