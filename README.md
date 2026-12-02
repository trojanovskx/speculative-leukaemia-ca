Speculative Leukaemia Treatment: An Interactive Cellular Automaton

1. Introduction

	This project is a full-screen cellular automaton based on Conway's Game of Life (Mitchell, 2009). When I first watched the simulation evolve, its spreading, competing and settling patterns reminded me of how I imagined cancer growing in the body, and how a treatment might fight it. Further research showed that cellular automata are in fact used in cancer research to model leukaemia (Saikawa et al., 2025), so I built the concept around this connection. The viewer uses the mouse or trackpad to inject "medicine" into a living grid that represents malignant cells in the blood. Injected cells are shown in red, and their offspring inherit the medicine, so each dose spreads, competes with the surrounding cells and eventually settles into stable structures. The work is not a medical model. It uses the simulation as a metaphor for the interaction between treatment and disease.


2. Background

	Leukaemia is a cancer of the blood in which abnormal cells multiply and crowd out healthy ones. One of the most promising recent treatments is chimeric antigen receptor (CAR) T-cell therapy, often called a "living drug": a patient's own immune cells are genetically engineered to recognise and destroy cancer cells, and have proved particularly effective against some leukaemias (Sun et al., 2024). The idea of a treatment that is alive, one that multiplies, spreads and competes inside the body, is the starting point for this project. It reimagines that idea as a metaphorical, interactive artwork.

	Cellular automata, grids of simple cells that update according to local rules, are also used as a scientific tool in leukaemia research. They can simulate complex biological systems with simple rules on a lattice, and reveal emergent behaviour across space and time (Saikawa et al., 2025, p. 3). Saikawa et al. (2025) used a three-dimensional cellular automaton to model leukaemic stem cells in acute myeloid leukaemia (AML) during chemotherapy. They found that stem cells persisting after treatment were associated with a higher risk of relapse (p. 1), a serious problem in a disease where more than half of adult patients relapse (p. 2). Where their model is designed to predict clinical outcomes, this project borrows the same principle (cells competing on a grid under local rules) for artistic rather than predictive purposes.


3. Implementation

3.1 System Architecture
	The system is split into three Python modules with separate responsibilities. main.py contains the model: a Grid class that stores cell states and counts neighbours, and a Simulation class that applies the update rules of Game of Life. visualiser.py creates a full-screen pygame window and runs the main loop, while mouse_injection.py contains a MouseInjector class that converts mouse input into changes to the grid and tracks which cells are "medicine". Each frame, the visualiser passes input events to the injector, advances the simulation by one generation, asks the injector to update the medicine lineage, and then draws every live cell.


3.2 Signal Processing
	
	The input signal is the position and state of the mouse or trackpad, read through pygame's event queue each frame. Three event types are used: a button press starts an injection, motion events continue it while the button is held, and a release stops it. A mouse_held flag distinguishes dragging from simple hovering. Each event's pixel position is converted to a grid cell by integer division by the cell size, quantising the continuous cursor position onto the discrete lattice. Any part of an injection falling outside the grid is discarded. 


3.3 Cellular Automata

	Grid. The simulation uses a two-dimensional cellular automaton implemented in main.py. The Grid class stores the cells as a list of rows, where each cell is either alive (1) or dead (0). The grid's size is calculated from the screen resolution and a chosen cell size: with 7-pixel cells on a 1728 × 1084 display, the grid contains 246 × 154 cells. At the start, and whenever the user presses Space, each cell is set to alive or dead at random with equal probability.
	Neighbourhood. Each cell interacts only with its eight immediate neighbours, the cells to the north, south, east, west and on the four diagonals, as in the lightbulb model described by Mitchell (2009, pp. 146–147). The count_neighbours method checks these eight positions and returns how many are alive.
	The rules can be summarised as follows. A live cell with fewer than two live neighbours dies (loneliness); a live cell with two or three live neighbours stays alive (survival); and a live cell with more than three live neighbours dies (overcrowding). A dead cell with exactly three live neighbours becomes alive (birth), while a dead cell with any other number of live neighbours stays dead (loneliness or overcrowding). These five cases are implemented in the next_state method (Mitchell, 2009, pp. 149–150).

3.4 Interface Design
	Interaction is handled by the MouseInjector class (mouse_injection.py). A single click injects one dose of medicine at the cursor's position; holding the button and dragging injects continuously along the path, and releasing it stops the injection. Pixel positions are converted to grid cells, and any part of a dose falling outside the grid is discarded.
	Each dose is a five-cell pattern first studied by Conway (Gardner, 1970). It is a small pattern that evolves for a long time before settling, chosen as a metaphor for a small dose with a large, lasting effect, echoing CAR-T therapy as a "living drug" (Sun et al., 2024).
	Injected cells become alive in the current grid and, from the next generation, follow exactly the same rules as every other cell. The viewer therefore changes the system's state but never its rules: a dose landing in empty space tends to grow, while one landing in a crowded region often breaks up. Through the lineage rule (Section 3.3), medicine passes to offspring and can travel with moving patterns.
	Colour makes the system readable. On a purple background representing the bloodstream, yellow cells are actively spreading malignant cells and green cells are stable cancerous cells, alive for ten or more consecutive generations. Red marks the medicine and its offspring, also evoking healthy red blood cells, while dark red marks medicine that has settled into stable structures. Medicine is checked first, so treated cells always appear red. Space restarts the simulation and Esc exits.


4. Results

https://www.youtube.com/watch?v=oACrhJuuUeQ


5. Reflection

	The project achieved its main objectives: a real-time, full-screen cellular automaton in which the viewer can inject "medicine" that spreads through and competes with a malignant cells and use object oriented programming. Separating the system into a model (main.py), a display (visualiser.py) and an interaction module (mouse_injection.py) made each part easier to develop. The colour language made the otherwise abstract dynamics readable, showing where the disease was active, where it had stabilised and where the treatment had taken hold.
	My main challenge was orienting myself within pygame, an extensive library with documentation that was difficult to approach as a newcomer. I used a large language model (LLM) as a learning aid: it summarised the relevant functions, such as the display, the event loop and drawing, and broke the work into small milestones that I implemented and tested myself. This made an unfamiliar tool approachable, although it also meant checking the LLM's suggestions against the official documentation and my own results. I was also initially confused by the grid storing cells as [y][x] (row first) rather than the intuitive (x, y), which caused bugs on non-square grids.

	The main limitation of the project is conceptual: the medicine follows exactly the same rules Game of Life rules as the cancer, so it can spread and compete but has no real power to destroy malignant cells. The work is therefore a metaphor for a living treatment rather than a model of a cure. The Game of Life is deterministic, whereas biological systems, and scientific models such as that of Saikawa et al. (2025), are stochastic. The grid uses fixed rather than wrap-around boundaries (Mitchell, 2009, pp. 147–148), and neighbour counting in pure Python limits the grid's size and speed.
	For simplicity, the injection currently uses a fixed five-cell pattern, the R-pentomino. A randomised injection pattern would make each dose unique and less predictable, better reflecting the variability of real treatment. A larger step would be to replace the Game of Life with rules designed specifically for this subject, informed by how leukaemia treatments recognise and kill cancer cells (Sun et al., 2024). Further improvements could include using NumPy to improve performance (increased frame rate, higher resolution and smaller cells) or on-screen count of medicine and cancer cells.
	Use of AI - I used Claude (Anthropic, 2026) as a learning aid throughout the project. I mainly used it to break the work into instructions and milestones, and to explain the parts of pygame-ce I needed (the display, the event loop, mouse events and drawing). I then wrote the code from these written instructions. I also used it to help build the logic of some methods, mainly the medicine lineage (medicine_parents and update in mouse_injection.py) when I reached a dead end. It supplied example code, which I then tried to rebuild and adapt myself until I understood the logic. All code was integrated, tested and debugged by me, and the concept, design decisions and report are my own. I also used it to help structure and rephrase parts of this report, which I then edited.


6. How to run

Requires Python 3.10 or newer (developed with Python 3.14).

1. Install the required package:
  
   pip install -r requirements.txt

2. Start the simulation by running the visualiser, which opens it in full screen:
   
   python src/visualiser.py
   

`main.py` (the Game of Life rules) and `mouse_injection.py` (the mouse interaction) are imported by `visualiser.py`, so they don't need to be run separately.


7. References

Mitchell, M. (2009) Complexity: A Guided Tour. Oxford: Oxford University Press.

pygame Community (2025) pygame-ce documentation (version 2.5.8). Available at: https://pyga.me/docs/ (Accessed: 1 December 2026).

Saikawa, Y., Komatsuzaki, T., Nishiyama, N. and Hatta, T. (2025) 'Cellular automata modelling of leukaemic stem cell dynamics in acute myeloid leukaemia: insights into predictive outcomes and targeted therapies', Royal Society Open Science, 12(1), 241202. doi:10.1098/rsos.241202.

Sun, D., Shi, X., Li, S., Wang, X., Yang, X. and Wan, M. (2024) 'CAR-T cell therapy: A breakthrough in traditional cancer treatment strategies (Review)', Molecular Medicine Reports, 29, 47. doi:10.3892/mmr.2024.13171.

Anthropic (2026) Claude (Claude Opus 5.5) [Large language model]. Available at: https://claude.ai (Accessed: 1 December 2026).
