from utils.helpers import getBodyKeys, getDistance, getNextHead, getSafeMove, moves


def findBestMove(mysnake, food):
    head = mysnake[0]
    bodyKeys = getBodyKeys(mysnake)

    safeMoves = [move for move in moves if tuple(getNextHead(head, move)) not in bodyKeys]

    if not safeMoves:
        return getSafeMove(tuple(head), bodyKeys)

    return min(safeMoves, key=lambda move: getDistance(getNextHead(head, move), food))
