import pygame

pygame.init()

WIDTH = 800
HEIGHT = 800 
BACKGROUND = (255, 255, 255)

LINE_COLOR = (64, 224, 208)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GREY = (211, 211, 211)

ROWS = 40
COLS = 40

CELL_SIZE = WIDTH // COLS

COLORS = {
    "empty": BACKGROUND,
    "obsticle": YELLOW,
    "start": GREEN,
    "goal": RED,
    "path": BLUE
}

class Cell:
    def __init__(self, row, col, size):
        self.row = row
        self.col = col
        self.size = size
        self.x = col * size
        self.y = row * size
        self.state = "empty"

    def __repr__(self):
        return f"Cell({self.row}, {self.col})"

    def draw(self, screen):
        pygame.draw.rect(screen, COLORS[self.state], (self.x, self.y, self.size, self.size))

grid = []
for row in range(ROWS):
    current_row = []
    for col in range(COLS):
        current_row.append(Cell(row, col, CELL_SIZE))
    grid.append(current_row)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pathfinder")


running = True

clock = pygame.time.Clock()

def draw_grid(screen):
    for i in range(COLS):
        x_vertical = (i + 1) * CELL_SIZE
        pygame.draw.line(screen, LINE_COLOR, (x_vertical,0), (x_vertical ,800), width=1)

    for i in range(ROWS):
        y_vertical = (i + 1) * CELL_SIZE
        pygame.draw.line(screen, LINE_COLOR, (0,y_vertical), (800,y_vertical), width=1)

def draw_cells(screen, grid):
    for row in grid:
        for cell in row:
            cell.draw(screen)

def find_cell(grid, mode):
    for row in grid:
        for cell in row:
            if cell.state == mode:
                return mode


mode = "empty"
start = False

while running:
    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.KEYDOWN:
            if start is not True:
                if event.key == pygame.K_1:
                    mode = "obsticle"
                elif event.key == pygame.K_2:
                    mode = "start"
                elif event.key == pygame.K_3:
                    mode = "goal"
                elif event.key == pygame.K_4:
                    mode = "empty"
                elif event.key == pygame.K_SPACE:
                    start = True
            else:
                print(1)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if start is not True:
                mouse_x, mouse_y = event.pos

                row = grid[mouse_y//CELL_SIZE][0].row
                col = grid[0][mouse_x//CELL_SIZE].col
                cell = grid[row][col]

                if event.button == 1:
                    if find_cell(grid, mode) not in ("start", "goal"):
                        cell.state = mode
                elif event.button == 3:
                    cell.state = "empty"
            else:
                print('2')

        
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BACKGROUND)
    draw_cells(screen, grid)
    draw_grid(screen)
    pygame.display.flip()

pygame.quit()