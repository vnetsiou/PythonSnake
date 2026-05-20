import heapq

from utils.helpers import getBodyKeys, getDistance, getNextHead, getSafeMove, reconstructPath, moves, top


def heuristic(current, foodKey):
    return getDistance(current, foodKey)


def findBestMove(mysnake, food):
    bodyKeys = getBodyKeys(mysnake)
    foodKey = (food[0], food[1])
    headKey = (mysnake[0][0], mysnake[0][1])

    counter = 0
    openSet = [(heuristic(headKey, foodKey), counter, headKey)]
    visited = {headKey}
    parent = {}
    gScore = {headKey: 0}
    found = False

    while openSet:
        _, _, current = heapq.heappop(openSet)

        if current == foodKey:
            found = True
            break

        for move in moves:
            nextKey = tuple(getNextHead(current, move))
            if nextKey not in visited and nextKey not in bodyKeys:
                newG = gScore[current] + 1
                counter += 1
                visited.add(nextKey)
                parent[nextKey] = current
                gScore[nextKey] = newG
                heapq.heappush(openSet, (newG + heuristic(nextKey, foodKey), counter, nextKey))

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

    counter = 0
    openSet = [(heuristic(headKey, foodKey), counter, headKey)]
    visited = {headKey}
    parent = {}
    gScore = {headKey: 0}
    found = False

    while openSet:
        _, _, current = heapq.heappop(openSet)

        if current == foodKey:
            found = True
            break

        for move in moves:
            nextKey = tuple(getNextHead(current, move))
            if nextKey not in visited and nextKey not in bodyKeys:
                newG = gScore[current] + 1
                counter += 1
                visited.add(nextKey)
                parent[nextKey] = current
                gScore[nextKey] = newG
                heapq.heappush(openSet, (newG + heuristic(nextKey, foodKey), counter, nextKey))

    if not found:
        return []

    return reconstructPath(parent, headKey, foodKey)
