import ctypes
import ctypes.wintypes
import os

import pygame
import settings
from algo.astar import findBestMove as findAstarMove, findPath as findAstarPath
from algo.bfs import findBestMove as findBfsMove, findPath as findBfsPath
from algo.greedy import findBestMove as findGreedyMove
from algo.hamiltonian import buildCycle, findBestMove as findHamiltonianMove
from game.food import createFoodSequence, getFood, getNextFood
from game.snake import INITIAL_SNAKE, checkGameOver, createSnake, moveSnake
from rendering import colors
from rendering.renders import drawButton, drawCell, drawCenteredText, drawDivider, drawFood, drawGrid, drawIconButton, drawMetricRow, drawOverlay, drawPanel, drawSection, drawSectionTitle, drawSlider, drawSnakeCell, drawStatusPill, drawText
from utils.helpers import getNextHead, setGridDimensions


ALGORITHMS = ["Greedy", "BFS", "A*", "Ham."]

def resetGame():
    mysnake = createSnake()
    foodIndex = 0
    food = getFood(foodSequence, foodIndex)
    return mysnake, food, foodIndex, 0, 0, False, False, True

def getMove(selectedAlgorithm, mysnake, food):
    if selectedAlgorithm == "Greedy":
        return findGreedyMove(mysnake, food)

    if selectedAlgorithm == "BFS":
        return findBfsMove(mysnake, food)

    if selectedAlgorithm == "A*":
        return findAstarMove(mysnake, food)

    if selectedAlgorithm == "Ham.":
        return findHamiltonianMove(mysnake, food)

    return findGreedyMove(mysnake, food)

def getPath(selectedAlgorithm, mysnake, food):
    if selectedAlgorithm == "BFS":
        return findBfsPath(mysnake, food)

    if selectedAlgorithm == "A*":
        return findAstarPath(mysnake, food)

    return []

def runBenchmark():
    results = {}

    for algorithm in ALGORITHMS:
        testSnake = createSnake()
        testFoodIndex = 0
        testFood = getFood(foodSequence, testFoodIndex)
        testMoves = 0
        testGameOver = False

        while not testGameOver and testMoves < settings.benchmarkMoveLimit:
            direction = getMove(algorithm, testSnake, testFood)
            nextHead = getNextHead(testSnake[0], direction)
            foundFood = nextHead == testFood

            if checkGameOver(testSnake, nextHead, foundFood):
                testGameOver = True
            else:
                moveSnake(testSnake, direction, foundFood)
                testMoves += 1
                if foundFood:
                    testFood, testFoodIndex = getNextFood(foodSequence, testFoodIndex, testSnake)

        totalCells = settings.gridRows * settings.gridColumns
        results[algorithm] = {
            "score": len(testSnake) - len(INITIAL_SNAKE),
            "moves": testMoves,
            "foodIndex": testFoodIndex,
            "gameOver": testGameOver,
            "efficiency": round((len(testSnake) - len(INITIAL_SNAKE)) / max(1, testMoves), 4),
            "coverage": round(len(testSnake) / totalCells * 100, 1),
        }

    return results

def getSliderValue(mouseX, slider, minValue, maxValue):
    clampedX = max(slider.x, min(mouseX, slider.x + slider.width))
    percent = (clampedX - slider.x) / slider.width
    valueRange = maxValue - minValue
    return int(minValue + percent * valueRange)

def fitCellSizeToScreen(workWidth, workHeight):
    maxByWidth = int(settings.windowWidth / settings.gridColumns)
    maxByHeight = int(settings.windowHeight / settings.gridRows)
    return max(1, min(maxByWidth, maxByHeight))

def applyGridSize(newColumns, newRows):
    global columns, rows, foodSequence, pendingGridColumns, pendingGridRows

    if newColumns == settings.gridColumns and newRows == settings.gridRows:
        return

    settings.gridColumns = newColumns
    settings.gridRows = newRows
    settings.cellSize = fitCellSizeToScreen(workWidth, workHeight)
    setGridDimensions(settings.gridColumns, settings.gridRows)
    buildCycle(settings.gridRows, settings.gridColumns)
    columns = settings.gridColumns
    rows = settings.gridRows
    foodSequence = createFoodSequence(rows, columns, INITIAL_SNAKE)
    pendingGridColumns = settings.gridColumns
    pendingGridRows = settings.gridRows

def updateLayout():
    global panelX, panelWidth
    global controlsSection, algorithmSection, gridSection, statsSection, benchmarkSection
    global algorithmButtons, columnsSlider, rowsSlider, speedSlider, playButton, pauseButton, restartButton, benchmarkButton

    panelX = settings.windowWidth + 24
    panelWidth = settings.panelWidth - 48

    # Heights derived from content:
    #   12 top-pad + content + 12 bottom-pad
    # controls:  12 + 44 (buttons) + 12 = 68  → round to 92 (adds breathing room)
    # algorithm: 12 + 34 (buttons) + 12 = 58  → 86
    # grid:      12 + (18+4+22)*3  + 12 = 156 → 170
    # stats:     12 + 18*3 (rows, 20px each) + 12 = 84 → 92
    # benchmark: 12 + 32 (btn) + 8 + 18 (hdr) + 2 (div) + 18*4 (rows) + 12 = 164 → 204
    GAP = 14
    y = 96
    controlsSection  = pygame.Rect(panelX, y, panelWidth, 100); y += 100 + GAP
    algorithmSection = pygame.Rect(panelX, y, panelWidth, 94);  y += 94  + GAP
    gridSection      = pygame.Rect(panelX, y, panelWidth, 178); y += 178 + GAP
    statsSection     = pygame.Rect(panelX, y, panelWidth, 128); y += 128 + GAP
    benchmarkSection = pygame.Rect(panelX, y, panelWidth, 212)

    iconButtonSize = 44
    iconGap = 14
    iconStartX = controlsSection.x + 16
    iconY = controlsSection.y + 44
    playButton    = pygame.Rect(iconStartX,                              iconY, iconButtonSize, iconButtonSize)
    pauseButton   = pygame.Rect(iconStartX + iconButtonSize + iconGap,   iconY, iconButtonSize, iconButtonSize)
    restartButton = pygame.Rect(iconStartX + (iconButtonSize + iconGap) * 2, iconY, iconButtonSize, iconButtonSize)

    algoButtonWidth = int((algorithmSection.width - 52) / 4)
    algoGap = 8
    algoY = algorithmSection.y + 46
    algorithmButtons = {
        "Greedy": pygame.Rect(algorithmSection.x + 14 + (algoButtonWidth + algoGap) * 0, algoY, algoButtonWidth, 34),
        "BFS":    pygame.Rect(algorithmSection.x + 14 + (algoButtonWidth + algoGap) * 1, algoY, algoButtonWidth, 34),
        "A*":     pygame.Rect(algorithmSection.x + 14 + (algoButtonWidth + algoGap) * 2, algoY, algoButtonWidth, 34),
        "Ham.":   pygame.Rect(algorithmSection.x + 14 + (algoButtonWidth + algoGap) * 3, algoY, algoButtonWidth, 34),
    }

    # sliders sit 22px below their label; label is 18px tall + 4px gap
    columnsSlider = pygame.Rect(gridSection.x + 16, gridSection.y + 60,  gridSection.width - 32, 22)
    rowsSlider    = pygame.Rect(gridSection.x + 16, gridSection.y + 106, gridSection.width - 32, 22)
    speedSlider   = pygame.Rect(gridSection.x + 16, gridSection.y + 152, gridSection.width - 32, 22)
    benchmarkButton = pygame.Rect(benchmarkSection.x + 16, benchmarkSection.y + 44, benchmarkSection.width - 32, 32)

def getWorkArea():
    try:
        rect = ctypes.wintypes.RECT()
        ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(rect), 0)
        return rect.left, rect.top, rect.right - rect.left, rect.bottom - rect.top
    except Exception:
        displayInfo = pygame.display.Info()
        return 0, 0, displayInfo.current_w, displayInfo.current_h

pygame.init()

workX, workY, workWidth, workHeight = getWorkArea()
os.environ["SDL_VIDEO_WINDOW_POS"] = str(workX + 8) + "," + str(workY + 8)
settings.totalWindowWidth = max(1, workWidth - 24)
settings.windowHeight = max(1, workHeight - 72)
settings.windowWidth = max(1, settings.totalWindowWidth - settings.panelWidth)
settings.cellSize = fitCellSizeToScreen(workWidth, workHeight)
setGridDimensions(settings.gridColumns, settings.gridRows)
buildCycle(settings.gridRows, settings.gridColumns)

MIN_GAME_WIDTH  = 300
MIN_GAME_HEIGHT = 200

screen = pygame.display.set_mode((settings.totalWindowWidth, settings.windowHeight), pygame.RESIZABLE)
pygame.display.set_caption(settings.gameTitle)
clock = pygame.time.Clock()
fontName = "Segoe UI"
titleFontName = "Segoe UI Semibold"
scoreFont = pygame.font.SysFont(fontName, 28)
gameOverFont = pygame.font.SysFont(titleFontName, 72)
messageFont = pygame.font.SysFont(fontName, 32)
panelTitleFont = pygame.font.SysFont(titleFontName, 38)
panelFont = pygame.font.SysFont(fontName, 25)
panelSmallFont = pygame.font.SysFont(fontName, 21)
panelTinyFont = pygame.font.SysFont(fontName, 18)
columns = settings.gridColumns
rows = settings.gridRows
foodSequence = createFoodSequence(rows, columns, INITIAL_SNAKE)

mysnake = createSnake()
foodIndex = 0
food = getFood(foodSequence, foodIndex)
frame_count = 0
moves = 0

running = True
gameOver = False
gamePaused = False
gameStarted = False
draggingGridSlider = None
pendingGridColumns = settings.gridColumns
pendingGridRows = settings.gridRows
selectedAlgorithm = "BFS"
benchmarkResults = {}

updateLayout()

while running:
    clock.tick(settings.fps)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        if event.type == pygame.WINDOWRESIZED:
            settings.totalWindowWidth = max(settings.panelWidth + MIN_GAME_WIDTH, event.x)
            settings.windowHeight     = max(MIN_GAME_HEIGHT, event.y)
            settings.windowWidth      = max(1, settings.totalWindowWidth - settings.panelWidth)
            settings.cellSize = fitCellSizeToScreen(workWidth, workHeight)
            setGridDimensions(settings.gridColumns, settings.gridRows)
            updateLayout()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mousePosition = event.pos
            for algorithm, button in algorithmButtons.items():
                if button.collidepoint(mousePosition) and algorithm in ALGORITHMS:
                    selectedAlgorithm = algorithm

            if playButton.collidepoint(mousePosition):
                if not gameStarted or gameOver:
                    mysnake, food, foodIndex, frame_count, moves, gameOver, gamePaused, gameStarted = resetGame()
                else:
                    gamePaused = False
            if restartButton.collidepoint(mousePosition):
                mysnake, food, foodIndex, frame_count, moves, gameOver, gamePaused, gameStarted = resetGame()
            if pauseButton.collidepoint(mousePosition) and gameStarted and not gameOver:
                gamePaused = not gamePaused
            if benchmarkButton.collidepoint(mousePosition):
                benchmarkResults = runBenchmark()
            if columnsSlider.collidepoint(mousePosition):
                draggingGridSlider = "columns"
                pendingGridColumns = getSliderValue(mousePosition[0], columnsSlider, settings.minGridColumns, settings.maxGridColumns)
            if rowsSlider.collidepoint(mousePosition):
                draggingGridSlider = "rows"
                pendingGridRows = getSliderValue(mousePosition[0], rowsSlider, settings.minGridRows, settings.maxGridRows)
            if speedSlider.collidepoint(mousePosition):
                settings.movePerFrames = getSliderValue(mousePosition[0], speedSlider, settings.maxMovePerFrames, settings.minMovePerFrames)
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if draggingGridSlider:
                applyGridSize(pendingGridColumns, pendingGridRows)
                mysnake, food, foodIndex, frame_count, moves, gameOver, gamePaused, gameStarted = resetGame()
                benchmarkResults = {}
            draggingGridSlider = None
        if event.type == pygame.MOUSEMOTION and draggingGridSlider:
            if draggingGridSlider == "columns":
                pendingGridColumns = getSliderValue(event.pos[0], columnsSlider, settings.minGridColumns, settings.maxGridColumns)
            if draggingGridSlider == "rows":
                pendingGridRows = getSliderValue(event.pos[0], rowsSlider, settings.minGridRows, settings.maxGridRows)
        if event.type == pygame.MOUSEMOTION and pygame.mouse.get_pressed()[0] and speedSlider.collidepoint(event.pos):
            settings.movePerFrames = getSliderValue(event.pos[0], speedSlider, settings.maxMovePerFrames, settings.minMovePerFrames)

    screen.fill(colors.bgColor)
    drawGrid(rows, columns, screen)
    path = getPath(selectedAlgorithm, mysnake, food) if gameStarted and not gameOver else []
    for pathCell in path[1:-1]:
        drawCell(pathCell[0], pathCell[1], colors.pathColor, screen, 0)
    for index, cell in enumerate(mysnake):
        cellColor = colors.snakeHeadColor if index == 0 else colors.snakeColor
        drawSnakeCell(cell[0], cell[1], cellColor, screen)
    drawFood(food[0], food[1], screen)
    drawText("Score: " + str(len(mysnake) - 3), scoreFont, colors.textColor, 15, 15, screen)
    drawText("Moves: " + str(moves), scoreFont, colors.textColor, 15, 45, screen)
    drawPanel(screen)
    drawText("Snake Lab", panelTitleFont, colors.darkTextColor, panelX, 16, screen)
    drawText("Pathfinding benchmark", panelTinyFont, colors.mutedTextColor, panelX, 60, screen)
    drawDivider(screen, 82)

    drawSection(screen, controlsSection)
    drawSection(screen, algorithmSection)
    drawSection(screen, gridSection)
    drawSection(screen, statsSection)
    drawSection(screen, benchmarkSection)

    status = "Paused" if gamePaused else "Running"
    if gameOver:
        status = "Game over"
    if not gameStarted:
        status = "Ready"

    statusColor = colors.successColor
    if status == "Paused":
        statusColor = colors.warningColor
    if status == "Game over":
        statusColor = colors.dangerColor
    if status == "Ready":
        statusColor = colors.mutedTextColor

    drawSectionTitle(screen, "Controls", panelTinyFont, controlsSection.x + 14, controlsSection.y + 12)
    drawIconButton(screen, playButton, "play", selected=gameStarted and not gamePaused and not gameOver)
    drawIconButton(screen, pauseButton, "pause", selected=gamePaused, disabled=not gameStarted or gameOver)
    drawIconButton(screen, restartButton, "restart", disabled=not gameStarted)
    drawStatusPill(screen, status, panelTinyFont, controlsSection.x + 220, controlsSection.y + 52, statusColor)

    drawSectionTitle(screen, "Algorithm", panelTinyFont, algorithmSection.x + 14, algorithmSection.y + 12)
    for algorithm, button in algorithmButtons.items():
        drawButton(screen, button, algorithm, panelFont, selectedAlgorithm == algorithm)

    displayedColumns = pendingGridColumns if draggingGridSlider == "columns" else settings.gridColumns
    displayedRows = pendingGridRows if draggingGridSlider == "rows" else settings.gridRows

    drawSectionTitle(screen, "Grid", panelTinyFont, gridSection.x + 14, gridSection.y + 12)
    drawText("Columns: " + str(displayedColumns), panelTinyFont, colors.darkTextColor, gridSection.x + 14, gridSection.y + 42, screen)
    drawSlider(screen, columnsSlider, displayedColumns, settings.minGridColumns, settings.maxGridColumns)
    drawText("Rows: " + str(displayedRows), panelTinyFont, colors.darkTextColor, gridSection.x + 14, gridSection.y + 88, screen)
    drawSlider(screen, rowsSlider, displayedRows, settings.minGridRows, settings.maxGridRows)
    drawText("Speed  —  cell " + str(settings.cellSize) + "px", panelTinyFont, colors.darkTextColor, gridSection.x + 14, gridSection.y + 134, screen)
    speedValue = settings.maxMovePerFrames - settings.movePerFrames + settings.minMovePerFrames
    drawSlider(screen, speedSlider, speedValue, settings.minMovePerFrames, settings.maxMovePerFrames)

    drawSectionTitle(screen, "Current run", panelTinyFont, statsSection.x + 14, statsSection.y + 12)
    drawMetricRow(screen, "Score",      len(mysnake) - 3, panelTinyFont, statsSection.x + 14, statsSection.y + 48, statsSection.width)
    drawMetricRow(screen, "Moves",      moves,            panelTinyFont, statsSection.x + 14, statsSection.y + 72, statsSection.width)
    drawMetricRow(screen, "Food index", foodIndex,        panelTinyFont, statsSection.x + 14, statsSection.y + 96, statsSection.width)

    drawSectionTitle(screen, "Benchmark", panelTinyFont, benchmarkSection.x + 14, benchmarkSection.y + 12)
    drawButton(screen, benchmarkButton, "Run Benchmark", panelFont)
    if benchmarkResults:
        # button ends at y+44+32=y+76 → table starts at y+88
        tableY = benchmarkSection.y + 88
        colAlgo  = benchmarkSection.x + 14
        colScore = benchmarkSection.x + 80
        colMoves = benchmarkSection.x + 136
        colEff   = benchmarkSection.x + 192
        colEnd   = benchmarkSection.x + 248
        colCov   = benchmarkSection.x + 304
        drawText("Algo",  panelTinyFont, colors.mutedTextColor, colAlgo,  tableY, screen)
        drawText("Score", panelTinyFont, colors.mutedTextColor, colScore, tableY, screen)
        drawText("Moves", panelTinyFont, colors.mutedTextColor, colMoves, tableY, screen)
        drawText("Eff.",  panelTinyFont, colors.mutedTextColor, colEff,   tableY, screen)
        drawText("End",   panelTinyFont, colors.mutedTextColor, colEnd,   tableY, screen)
        drawText("Cov%",  panelTinyFont, colors.mutedTextColor, colCov,   tableY, screen)
        drawDivider(screen, tableY + 22)
        rowY = tableY + 32
        for algorithm in ALGORITHMS:
            result = benchmarkResults[algorithm]
            drawText(algorithm,                   panelTinyFont, colors.darkTextColor, colAlgo,  rowY, screen)
            drawText(str(result["score"]),        panelTinyFont, colors.darkTextColor, colScore, rowY, screen)
            drawText(str(result["moves"]),        panelTinyFont, colors.darkTextColor, colMoves, rowY, screen)
            drawText(str(result["efficiency"]),   panelTinyFont, colors.darkTextColor, colEff,   rowY, screen)
            endText  = "Dead" if result["gameOver"] else "Max"
            endColor = colors.dangerColor if result["gameOver"] else colors.mutedTextColor
            drawText(endText,                     panelTinyFont, endColor,             colEnd,   rowY, screen)
            drawText(str(result["coverage"]) + "%", panelTinyFont, colors.darkTextColor, colCov, rowY, screen)
            rowY += 22
    else:
        drawText("Run to compare algorithms", panelTinyFont, colors.mutedTextColor, benchmarkSection.x + 14, benchmarkSection.y + 86, screen)
    if not gameStarted:
        drawCenteredText("Choose settings and press Start", messageFont, colors.textColor, settings.windowHeight / 2 - 20, screen)

    frame_count += 1
    if gameStarted and not gamePaused and not gameOver and frame_count%settings.movePerFrames == 0:

        direction = getMove(selectedAlgorithm, mysnake, food)
        nextHead = getNextHead(mysnake[0], direction)
        foundFood = nextHead == food
        if checkGameOver(mysnake, nextHead, foundFood):
            gameOver = True
        else:
            moveSnake(mysnake, direction, foundFood)
            moves += 1
            if foundFood:
                food, foodIndex = getNextFood(foodSequence, foodIndex, mysnake)
    if gameOver:
        drawOverlay(screen)
        drawCenteredText("GAME OVER", gameOverFont, colors.foodColor, settings.windowHeight / 2 - 50, screen)
        drawCenteredText("Final score: " + str(len(mysnake) - 3), messageFont, colors.textColor, settings.windowHeight / 2 + 15, screen)
        drawCenteredText("Moves: " + str(moves), messageFont, colors.textColor, settings.windowHeight / 2 + 50, screen)
    if gamePaused and not gameOver:
        drawOverlay(screen)
        drawCenteredText("PAUSED", gameOverFont, colors.textColor, settings.windowHeight / 2 - 35, screen)
    pygame.display.flip()

pygame.quit()
