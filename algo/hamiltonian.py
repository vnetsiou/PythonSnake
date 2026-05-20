from utils.helpers import getBodyKeys, getNextHead, getSafeMove, moves, top

_order = {}
_reverse = {}


def buildCycle(rows, cols):
    global _order, _reverse

    if rows % 2 != 0 and cols % 2 != 0:
        _order = {}
        _reverse = {}
        return

    if cols % 2 == 0:
        _order = _buildByCols(rows, cols)
    else:
        _order = _buildByRows(rows, cols)

    _reverse = {v: k for k, v in _order.items()}


def _buildByCols(rows, cols):
    # cols is even.
    # Top row left-to-right, then zigzag columns cols-1..1 (skipping row 0),
    # then col 0 bottom-to-top (skipping row 0). Closes at (1,0)→(0,0).
    order = {}
    idx = 0

    for c in range(cols):
        order[(0, c)] = idx
        idx += 1

    going_down = True
    for c in range(cols - 1, 0, -1):
        if going_down:
            for r in range(1, rows):
                order[(r, c)] = idx
                idx += 1
        else:
            for r in range(rows - 1, 0, -1):
                order[(r, c)] = idx
                idx += 1
        going_down = not going_down

    for r in range(rows - 1, 0, -1):
        order[(r, 0)] = idx
        idx += 1

    return order


def _buildByRows(rows, cols):
    # rows is even (cols is odd).
    # Left col top-to-bottom, then zigzag rows rows-1..1 (skipping col 0),
    # then row 0 right-to-left (skipping col 0). Closes at (0,1)→(0,0).
    order = {}
    idx = 0

    for r in range(rows):
        order[(r, 0)] = idx
        idx += 1

    going_right = True
    for r in range(rows - 1, 0, -1):
        if going_right:
            for c in range(1, cols):
                order[(r, c)] = idx
                idx += 1
        else:
            for c in range(cols - 1, 0, -1):
                order[(r, c)] = idx
                idx += 1
        going_right = not going_right

    for c in range(cols - 1, 0, -1):
        order[(0, c)] = idx
        idx += 1

    return order


def findBestMove(mysnake, food):
    if not _order:
        return getSafeMove(tuple(mysnake[0]), getBodyKeys(mysnake))

    head = mysnake[0]
    headKey = tuple(head)

    if headKey not in _order:
        return getSafeMove(headKey, getBodyKeys(mysnake))

    nextCell = _reverse[(_order[headKey] + 1) % len(_order)]

    bodyKeys = getBodyKeys(mysnake)
    if nextCell in bodyKeys:
        return getSafeMove(headKey, bodyKeys)

    for move in moves:
        if tuple(getNextHead(head, move)) == nextCell:
            return move

    return top
