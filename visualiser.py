import pygame
from main import Grid, Simulation
from mouse_injection import MouseInjector

# how many pixels will one cell have:
cell_size = 7

pygame.init()

screen = pygame.display.set_mode(size = (0,0), flags = pygame.FULLSCREEN)
clock = pygame.time.Clock()
width, height = screen.get_size()

# figuring out how many cells fits dimensions of the screen using // because we need whole number
cols = width // cell_size
rows = height // cell_size

# created objects from mouse_injection.py 
injector = MouseInjector(cols, rows, cell_size)
# created objects grid and simulation from main.py
grid = Grid(cols, rows)
grid.randomise()
simulation = Simulation(grid)
# simulation.run() is not used here because it blocks the visualiser and runs simulation only in terminal

print(cols, rows)

# colours
BACKGROUND = (150, 100, 250)
CELL_COLOUR = (255, 230, 120)
STABLE_COLOUR = (60, 220, 90)
MEDICINE_COLOUR = (230, 40, 50)
MEDICINE_STABLE_COLOUR = (120, 0, 30)

# how many generations count as "stable"
STABLE_AGE = 10

# make_age_grid uses similar logic like make_empty_grid from main.py
def make_age_grid():
    """Return a rows x cols grid of zeros: one 'generations alive' counter per cell."""
    age = []
    for y in range(rows):
        row = []
        for x in range(cols):
            row.append(0)
        age.append(row)
    return age

age = make_age_grid()

# variable setting the display to be running in loop
running = True 

while running:
    screen.fill(BACKGROUND)
    for event in pygame.event.get():
        # Cmd+Q quits
        if event.type == pygame.QUIT: 
            running = False
        # Esc quits    
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        # Space bar restarts the simulation    
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            simulation.grid.randomise()
            age = make_age_grid()
            injector.reset()
        injector.handle_event(event, simulation.grid, age)
    
    old_grid = simulation.grid
    simulation.step()
    injector.update(old_grid, simulation.grid)   # medicine passes to offspring
    
    # drawing cells: visiting every cell
    for y in range(rows):
        for x in range(cols):
            if simulation.grid.is_alive(x,y):
                # age the cell
                age[y][x] += 1
                if injector.is_medicine(x, y):
                    if age[y][x] >= STABLE_AGE:
                        colour = MEDICINE_STABLE_COLOUR
                    else:
                        colour = MEDICINE_COLOUR
                elif age[y][x] >= STABLE_AGE:
                    colour = STABLE_COLOUR
                else:
                    colour = CELL_COLOUR
                left = x * cell_size
                top = y * cell_size
                pygame.draw.rect(screen, colour, (left,top,cell_size - 1,cell_size - 1))
            else:
                age[y][x] = 0
                
    pygame.display.flip()   
    
    clock.tick(60) 
    
pygame.quit()
        
        

    