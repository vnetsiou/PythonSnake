import pygame
import settings
from rendering import colors


def getBoardOffset(rows, columns):
    gridWidth = columns * settings.cellSize
    gridHeight = rows * settings.cellSize
    offsetX = int((settings.windowWidth - gridWidth) / 2)
    offsetY = int((settings.windowHeight - gridHeight) / 2)

    return max(0, offsetX), max(0, offsetY)


def drawGrid(rows, columns, screen):
    cellSize = settings.cellSize
    offsetX, offsetY = getBoardOffset(rows, columns)

    boardRect = pygame.Rect(0, 0, settings.windowWidth, settings.windowHeight)
    pygame.draw.rect(screen, colors.boardBgColor, boardRect)

    for row in range(rows):
        for column in range(columns):
            x = offsetX + column * cellSize
            y = offsetY + row * cellSize
            pygame.draw.rect(screen, colors.gridColor, (x, y, cellSize, cellSize), 1)


def drawCell(row, column, color, screen, outline=1):
    cellSize = settings.cellSize
    offsetX, offsetY = getBoardOffset(settings.gridRows, settings.gridColumns)
    x = offsetX + column * cellSize
    y = offsetY + row * cellSize
    if len(color) == 4:
        surface = pygame.Surface((cellSize, cellSize), pygame.SRCALPHA)
        pygame.draw.rect(surface, color, (0, 0, cellSize, cellSize), outline)
        screen.blit(surface, (x, y))
    else:
        pygame.draw.rect(screen, color, (x, y, cellSize, cellSize), outline)


def drawText(text, font, color, x, y, screen):
    textSurface = font.render(text, True, color)
    screen.blit(textSurface, (x, y))


def drawCenteredText(text, font, color, y, screen):
    textSurface = font.render(text, True, color)
    x = (settings.windowWidth - textSurface.get_width()) / 2
    screen.blit(textSurface, (x, y))


def drawFood(row, column, screen):
    cellSize = settings.cellSize
    offsetX, offsetY = getBoardOffset(settings.gridRows, settings.gridColumns)
    cx = offsetX + column * cellSize + cellSize // 2
    cy = offsetY + row * cellSize + cellSize // 2
    radius = max(2, cellSize // 2 - 2)
    pygame.draw.circle(screen, colors.foodColor, (cx, cy), radius)


def drawSnakeCell(row, column, color, screen):
    cellSize = settings.cellSize
    offsetX, offsetY = getBoardOffset(settings.gridRows, settings.gridColumns)
    x = offsetX + column * cellSize
    y = offsetY + row * cellSize
    pad = max(1, cellSize // 8)
    radius = max(2, cellSize // 4)
    rect = pygame.Rect(x + pad, y + pad, cellSize - pad * 2, cellSize - pad * 2)
    pygame.draw.rect(screen, color, rect, border_radius=radius)


def drawOverlay(screen):
    overlay = pygame.Surface((settings.windowWidth, settings.windowHeight), pygame.SRCALPHA)
    overlay.fill((*colors.overlayColor, 190))
    screen.blit(overlay, (0, 0))


def drawPanel(screen):
    panelRect = pygame.Rect(settings.windowWidth, 0, settings.panelWidth, settings.windowHeight)
    pygame.draw.rect(screen, colors.panelBgColor, panelRect)
    pygame.draw.line(screen, colors.snakeColor, (settings.windowWidth, 0), (settings.windowWidth, settings.windowHeight), 2)
    pygame.draw.line(screen, colors.snakeColor, (settings.windowWidth, 0), (settings.windowWidth + settings.panelWidth, 0), 3)


def drawSection(screen, rect):
    pygame.draw.rect(screen, colors.panelSectionColor, rect, border_radius=12)


def drawDivider(screen, y):
    x = settings.windowWidth + 24
    width = settings.panelWidth - 48
    pygame.draw.line(screen, colors.panelBorderColor, (x, y), (x + width, y), 1)


def drawButton(screen, rect, text, font, selected=False, disabled=False):
    mousePosition = pygame.mouse.get_pos()
    isHovered = rect.collidepoint(mousePosition)

    color = colors.buttonColor
    textColor = colors.buttonTextColor

    if selected:
        color = colors.buttonSelectedColor
        textColor = colors.textColor
    elif disabled:
        color = colors.buttonDisabledColor
        textColor = colors.mutedTextColor
    elif isHovered:
        color = colors.buttonHoverColor

    pygame.draw.rect(screen, color, rect, border_radius=8)

    textSurface = font.render(text, True, textColor)
    x = rect.x + (rect.width - textSurface.get_width()) / 2
    y = rect.y + (rect.height - textSurface.get_height()) / 2
    screen.blit(textSurface, (x, y))


def drawIconButton(screen, rect, icon, selected=False, disabled=False):
    mousePosition = pygame.mouse.get_pos()
    isHovered = rect.collidepoint(mousePosition)

    color = colors.buttonColor
    iconColor = colors.buttonTextColor

    if selected:
        color = colors.buttonSelectedColor
        iconColor = colors.textColor
    elif disabled:
        color = colors.buttonDisabledColor
        iconColor = colors.mutedTextColor
    elif isHovered:
        color = colors.buttonHoverColor

    pygame.draw.rect(screen, color, rect, border_radius=10)

    centerX = rect.centerx
    centerY = rect.centery

    if icon == "play":
        points = [
            (centerX - 6, centerY - 10),
            (centerX - 6, centerY + 10),
            (centerX + 10, centerY)
        ]
        pygame.draw.polygon(screen, iconColor, points)
    elif icon == "pause":
        pygame.draw.rect(screen, iconColor, (centerX - 9, centerY - 10, 6, 20), border_radius=2)
        pygame.draw.rect(screen, iconColor, (centerX + 3, centerY - 10, 6, 20), border_radius=2)
    elif icon == "restart":
        arcRect = pygame.Rect(centerX - 12, centerY - 12, 24, 24)
        pygame.draw.arc(screen, iconColor, arcRect, 0.6, 5.4, 3)
        points = [
            (centerX + 10, centerY - 12),
            (centerX + 16, centerY - 5),
            (centerX + 6, centerY - 4)
        ]
        pygame.draw.polygon(screen, iconColor, points)


def drawSectionTitle(screen, text, font, x, y):
    textHeight = font.size(text)[1]
    dotY = y + textHeight // 2
    pygame.draw.circle(screen, colors.snakeColor, (x + 4, dotY), 4)
    textSurface = font.render(text, True, colors.darkTextColor)
    screen.blit(textSurface, (x + 14, y))


def drawMetricRow(screen, label, value, font, x, y, sectionWidth=400):
    labelSurface = font.render(label, True, colors.mutedTextColor)
    valueSurface = font.render(str(value), True, colors.darkTextColor)
    screen.blit(labelSurface, (x, y))
    screen.blit(valueSurface, (x + sectionWidth - valueSurface.get_width() - 28, y))


def drawStatusPill(screen, text, font, x, y, color):
    textSurface = font.render(text, True, colors.textColor)
    paddingX = 12
    paddingY = 5
    rect = pygame.Rect(x, y, textSurface.get_width() + paddingX * 2, textSurface.get_height() + paddingY * 2)
    pygame.draw.rect(screen, color, rect, border_radius=8)
    screen.blit(textSurface, (x + paddingX, y + paddingY))


def drawSlider(screen, rect, value, minValue, maxValue):
    trackY = rect.y + int(rect.height / 2)
    pygame.draw.line(screen, colors.panelBorderColor, (rect.x, trackY), (rect.x + rect.width, trackY), 4)

    percent = (value - minValue) / (maxValue - minValue)
    fillWidth = int(rect.width * percent)
    pygame.draw.line(screen, colors.buttonSelectedColor, (rect.x, trackY), (rect.x + fillWidth, trackY), 4)

    handleX = rect.x + fillWidth
    pygame.draw.circle(screen, colors.buttonSelectedColor, (handleX, trackY), 9)
    pygame.draw.circle(screen, colors.panelSectionColor, (handleX, trackY), 4)
