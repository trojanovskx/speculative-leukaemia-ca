import pygame

# Shape of one injection -a 5-cell pattern that keeps evolving for about 1,100 generations. Each pair is (dx, dy) relative to the clicked cell.
INJECTION_SHAPE = [(0, -1), (1, -1), (-1, 0), (0, 0), (0, 1)]

class MouseInjector:
    
    def __init__(self, cols, rows, cell_size):
        self.cols = cols
        self.rows = rows
        self.cell_size = cell_size
        self.mouse_held = False
        self.medicine = self.make_injection_grid()
    
    # injection logic for mouse events in handle_event
    def inject_at(self, pos, grid, age):
            mouse_x, mouse_y = pos
            cell_x = mouse_x // self.cell_size
            cell_y = mouse_y // self.cell_size
            self.stamp(grid, age, cell_x, cell_y)
        
    # handles mouse click on the grid and prints the position dimension
    def handle_event(self, event, grid, age):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.mouse_held = True
            self.inject_at(event.pos, grid, age)
            
        if event.type == pygame.MOUSEMOTION and self.mouse_held:
            self.inject_at(event.pos, grid, age)
            
        if event.type == pygame.MOUSEBUTTONUP:
            self.mouse_held = False
            
    # injection dose stamp - offsets injection shape coordinates
    def stamp(self, grid, age, cell_x, cell_y):
        for (dx, dy) in INJECTION_SHAPE:
            x = cell_x + dx
            y = cell_y + dy
            if 0 <= x < self.cols and 0 <= y < self.rows:
                grid.set_cell(x, y, 1)
                age[y][x] = 0
                self.medicine[y][x] = 1
    
    # builds the injector's memory of where the medicine is         
    def make_injection_grid(self):
        """Return a rows x cols grid of zeros: 1 will mark a medicine cell."""
        grid = []
        for y in range(self.rows):
            row = []
            for x in range(self.cols):
                row.append(0)
            grid.append(row)
        return grid
    
    def reset(self):
        """Clear all medicine (used when Space restarts)."""
        self.medicine = self.make_injection_grid()
        
    def is_medicine(self, x, y):
        """True if the cell at (x, y) is medicine."""
        return self.medicine[y][x] == 1
    
    # counts how many of this cell's 8 neighbours were alive and medicine in the previous generation
    def medicine_parents(self, old_grid, x, y):
        """Count this cell's neighbours that were alive AND medicine in the previous generation."""
        count = 0
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue                      # skip the cell itself
                nx = x + dx
                ny = y + dy
                # is_alive is checked first: it returns False off the grid,
                # so self.medicine is only read for valid positions
                if old_grid.is_alive(nx, ny) and self.medicine[ny][nx] == 1:
                    count += 1
        return count

    def update(self, old_grid, new_grid):
        """After each generation, work out which living cells are medicine."""
        new_medicine = self.make_injection_grid()

        for y in range(self.rows):
            for x in range(self.cols):
                if new_grid.is_alive(x, y):
                    if old_grid.is_alive(x, y):
                        # survived: keeps its mark from before
                        new_medicine[y][x] = self.medicine[y][x]
                    elif self.medicine_parents(old_grid, x, y) >= 2:
                        # just born, and most of its 3 parents were medicine
                        new_medicine[y][x] = 1

        self.medicine = new_medicine
        
        

