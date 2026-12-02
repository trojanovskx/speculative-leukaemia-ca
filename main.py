import random
import time
#time.sleep(2)
    
class Grid:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.cells = self.make_empty_grid()  
            
    def make_empty_grid(self):
        cells = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                row.append(0)           # adds a zero to the current row. Zero represents a dead cell.
            cells.append(row)
        return cells
    
    def randomise(self):
        for y in range(self.height):
            for x in range(self.width):
                self.cells[y][x] = random.choice([0,1])
                
    def set_cell(self, x, y, value):
        self.cells[y][x] = value
    
    def is_alive(self, x, y):
        if x < 0 or x >= self.width:
            return False
        if y < 0 or y >= self.height:
            return False
        if self.cells[y][x] == 1:
            return True
        else:
            return False
        
    def count_neighbours(self, x, y):
        count = 0
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                if self.is_alive(x + dx, y + dy):
                    count += 1
        return count

    def inspect_grid(self):
            for y in range(self.height):
                print(f"Row {y}: {self.cells[y]}")
    
    def show(self):
        for row in self.cells:
            line = ""
            for cell in row:
                if cell == 1:
                    line = line + "*"
                else:
                    line = line + " "
            print(line)
                
# grid = Grid(width=10, height=10)
# grid.randomise()
# grid.set_cell(6, 4, 1)
# print(grid.is_alive(3,6))
# print(grid.count_neighbours(2, 7))
# grid.inspect_grid()

class Simulation:
    def __init__(self, grid):
        self.grid = grid
        
    # Game of Life rules
    def next_state(self, x, y):
        neighbours = self.grid.count_neighbours(x, y)
        if self.grid.is_alive(x, y):
            # Loneliness: a live cell with fewer than 2 neighbours dies
            if neighbours < 2:  
                return 0
            # Survival: a live cell with 2 or 3 neighbours stays alive
            elif neighbours == 2 or neighbours == 3:
                return 1
            # Overcrowding: a live cell with more than 3 neighbours dies
            else:
                return 0
        else:
            # Birth: a dead cell with exactly 3 neighbours becomes alive
            if neighbours == 3:
                return 1
            # Loneliness / overcrowding: any other dead cell stays dead
            else:
                return 0
    
        
    def step(self):
        new_grid = Grid(self.grid.width, self.grid.height)
        for y in range(self.grid.height):
            for x in range(self.grid.width):
                new_state = self.next_state(x, y)
                new_grid.set_cell(x, y, new_state)
        self.grid = new_grid

    
    def run(self, delay = 0.05):
        while True:
            self.step()
            self.grid.show()
            print("----------------------")
            time.sleep(delay)
            

# grid = Grid(1000, 1000)
# grid.randomise()
# simulation = Simulation(grid)
# simulation.run()
