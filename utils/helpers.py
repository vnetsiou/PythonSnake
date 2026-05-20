import settings


top = [-1, 0]
bottom = [1, 0]
left = [0, -1]
right = [0, 1]
moves = [top, bottom, left, right]

columns = settings.gridColumns
rows = settings.gridRows


def setGridDimensions(columnsValue, rowsValue):
    global columns, rows

    columns = columnsValue
    rows = rowsValue


def getNextHead(head, direction):
    nextHead = [head[0] + direction[0], head[1] + direction[1]]

    if nextHead[0] < 0: nextHead[0] = rows - 1
    if nextHead[0] > rows - 1: nextHead[0] = 0
    if nextHead[1] < 0: nextHead[1] = columns - 1
    if nextHead[1] > columns - 1: nextHead[1] = 0

    return nextHead


def getDistance(position, food):
    vertical = abs(food[0] - position[0])
    horizontal = abs(food[1] - position[1])

    vertical = min(vertical, rows - vertical)
    horizontal = min(horizontal, columns - horizontal)

    return vertical + horizontal


def getBodyKeys(mysnake):
    bodyKeys = set()

    for cell in mysnake[1:]:
        bodyKeys.add((cell[0], cell[1]))

    return bodyKeys


def getSafeMove(headKey, bodyKeys):
    for move in moves:
        nextHead = getNextHead(headKey, move)
        nextKey = tuple(nextHead)
        if nextKey not in bodyKeys:
            return move

    return top


def reconstructPath(parent, headKey, foodKey):
    path = []
    current = foodKey
    while current != headKey:
        if current not in parent:
            return []
        path.append(current)
        current = parent[current]
    path.append(headKey)
    path.reverse()
    return path
