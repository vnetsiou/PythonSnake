from collections import deque

from utils.helpers import getBodyKeys, getNextHead, getSafeMove, reconstructPath, moves, top


def findBestMove(mysnake, food):
    bodyKeys = getBodyKeys(mysnake)
    foodKey = (food[0], food[1])
    headKey = (mysnake[0][0], mysnake[0][1])

    queue = deque([headKey])
    visited = {headKey}
    parent = {}
    found = False

    while queue:
        current = queue.popleft()
        if current == foodKey:
            found = True
            break

        for move in moves:
            nextKey = tuple(getNextHead(current, move))
            if nextKey not in visited and nextKey not in bodyKeys:
                queue.append(nextKey)
                visited.add(nextKey)
                parent[nextKey] = current

    if not found:
        return getSafeMove(headKey, bodyKeys)

    path = reconstructPath(parent, headKey, foodKey)
    if not path:
        return getSafeMove(headKey, bodyKeys)

    firstStep = path[1]
    for move in moves:
        if tuple(getNextHead(headKey, move)) == firstStep:
            return move

    return top


def findPath(mysnake, food):
    bodyKeys = getBodyKeys(mysnake)
    foodKey = (food[0], food[1])
    headKey = (mysnake[0][0], mysnake[0][1])

    queue = deque([headKey])
    visited = {headKey}
    parent = {}
    found = False

    while queue:
        current = queue.popleft()
        if current == foodKey:
            found = True
            break

        for move in moves:
            nextKey = tuple(getNextHead(current, move))
            if nextKey not in visited and nextKey not in bodyKeys:
                queue.append(nextKey)
                visited.add(nextKey)
                parent[nextKey] = current

    if not found:
        return []

    return reconstructPath(parent, headKey, foodKey)
