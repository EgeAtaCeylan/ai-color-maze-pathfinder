"""
A* Search solver for the Color Maze project.

The board is represented as a 2D grid:
- "X" marks walls.
- 0 marks cells that still need to be colored.
- 1 marks cells already colored by the agent.
- "S" marks the current agent position.

A* uses f(n) = g(n) + h(n), where g(n) is the real distance traveled so far
and h(n) is the number of remaining uncolored cells. This heuristic guides the
search toward states that are closer to the goal while preserving optimality for
this project model.
"""

import copy       # Used to duplicate grid states without modifying parent states.
import time       # Used to measure total CPU/runtime for each search run.
import heapq      # Provides the priority queue used as the search frontier.
import psutil     # Used to report process and system memory usage.

class State():
    """Stores one searchable board configuration and its path metadata."""

    def __init__(self, grid_snapshot, f, parent_state, coming_from, distance, real_cost) -> None:
        # Full board snapshot for this node. It includes walls, colored cells,
        # uncolored cells, and the current agent position.
        self.grid_snapshot = grid_snapshot
        # Priority value used by the heap. In UCS this stays equivalent to the
        # real path cost; in A* it becomes real cost + heuristic.
        self.f = f
        # Parent pointer is used later to reconstruct the solution path.
        self.parent_state = parent_state
        # Direction taken from the parent state to reach this state.
        self.coming_from = coming_from
        # Step cost of the move that produced this state.
        self.distance = distance
        self.uncolored_cell_count = 0
        # Total distance traveled from the initial state to this state.
        self.real_cost = real_cost
        # Scan the grid once to locate the agent and count remaining cells.
        for i in range(0, len(self.grid_snapshot)):
            for j in range(0, len(self.grid_snapshot[0])):
                if (grid_snapshot[i][j] == "S"):
                    self.agent_i = i
                    self.agent_j = j
                elif (grid_snapshot[i][j] == 0):
                    self.uncolored_cell_count += 1
        # For A*, this adds the heuristic value h(n). In the UCS file the
        # comparison method uses real_cost, so this value does not control order.
        self.f += self.uncolored_cell_count

    def print_grid_snapshot(self):
        """Print the board in a readable matrix format."""
        for i in range(0, len(self.grid_snapshot)):
            for j in range(0, len(self.grid_snapshot[0])):
                print(self.grid_snapshot[i][j], end=" ")

            print()


    # Heap ordering for A* uses the combined f value.
    def __lt__(self,other):
        return (self.f < other.f)

    def calculate_uncolored_cell_count(self):
        """Recalculate the number of uncolored cells in the current board."""
        uncolored_cells = 0
        for i in range(0, len(self.grid_snapshot)):
            for j in range(0, len(self.grid_snapshot[0])):
                if (self.grid_snapshot[i][j] == 0):
                    uncolored_cells += 1

        return uncolored_cells



'''demoGrid =  [["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X",0,"X","X","X","X","X"],
            ["X","X","X","S",0,"X","X","X","X","X"],
            ["X","X","X","X",0,"X","X","X","X","X"],
            ["X","X","X","X",0,"X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"]]'''

'''Memory usage: 38.78 MB
Total time is :  0.0022389888763427734
Total distance travelled is:  5
Total number of expanded nodes is:  5
RAM Used (GB): 8.756514816
Total Cells to be colored :  4
[5, 5, 5, 0.0022389888763427734, 38.78125]'''



demoGrid =  [["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"],
            ["X","X",0, 0, 0, 0, 0, 0,"X","X"],
            ["X","X",0, "X", "X", "X", "X", 0,"X","X"],
            ["X","X",0, 0, "X", "X", "X", 0,"X","X"],
            ["X","X","X", "X", "X", "X", "X", 0,"X","X"],
            ["X","X",0,"X","X","X","X",0,"X","X"],
            ["X","X","S", 0, 0, 0, 0, 0,"X","X"],
            ["X","X","X","X","X","X","X","X","X","X"]]


'''
Memory usage: 38.77 MB
Total time is :  0.011068105697631836
Total distance travelled is:  20
Total number of expanded nodes is:  13
RAM Used (GB): 8.747429888
Total Cells to be colored :  19
[20, 20, 13, 0.011068105697631836, 38.7734375]
'''




demoGrid =  [["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"],
            ["X","X",0, 0, 0, 0, 0, 0,"X","X"],
            ["X","X",0, "X", "X", "X", "X", 0,"X","X"],
            ["X","X",0, 0, "X", "X", "X", 0,"X","X"],
            ["X","X","X", "X", "X", "X", "X", 0,"X","X"],
            ["X","X",0, 0, 0, 0, 0, 0,"X","X"],
            ["X","X","S", 0, 0, 0, 0, 0,"X","X"],
            ["X","X","X","X","X","X","X","X","X","X"]]
#A* 0.1120157241821289
'''
Memory usage: 38.79 MB
Total time is :  0.10012412071228027
Total distance travelled is:  28
Total number of expanded nodes is:  50
RAM Used (GB): 8.774709248
Total Cells to be colored :  23
[24, 28, 50, 0.10012412071228027, 38.78515625]'''

'''demoGrid= [["X","X","X","X","X","X","X","X","X","X"],
            ["X","S",0,0,"X","X","X","X","X","X"],
            ["X","X","X",0,0,"X","X","X","X","X"],
            ["X","X","X","X",0,"X","X","X","X","X"],
            ["X","X","X","X",0,"X",0,0,0,"X"],
            ["X","X","X","X",0,"X",0,"X",0,"X"],
            ["X","X","X","X",0,"X",0,"X",0,"X"],
            ["X","X","X","X",0,"X",0,"X",0,"X"],
            ["X",0,0,0,0,0,0,"X",0,"X"],
            ["X","X","X","X","X","X","X","X","X","X"]]'''


'''
Memory usage: 38.77 MB
Total time is :  0.019295930862426758
Total distance travelled is:  28
Total number of expanded nodes is:  20
RAM Used (GB): 8.77017088
Total Cells to be colored :  25
[26, 28, 20, 0.019295930862426758, 38.765625]
'''


'''demoGrid= [["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"],
            ["X","X","X","X","X","X","X","X","X","X"],
            [0,0,0,0,0,0,0,"X","X","X"],
            ["X","X",0,"X",0,"X",0,"X","X","X"],
            ["X","X",0,"X",0,"X",0,"X","X","X"],
            ["X","X","S","X",0,"X",0,"X","X","X"],
            ["X","X",0,0,0,"X",0,0,"X","X"],
            ["X","X","X","X","X","X","X","X","X","X"]]'''

'''
Memory usage: 39.01 MB
Total time is :  0.18226099014282227
Total distance travelled is:  28
Total number of expanded nodes is:  82
RAM Used (GB): 8.773922816
Total Cells to be colored :  20
[21, 28, 82, 0.18226099014282227, 39.0078125]'''


'''
MEDIUM 
'''
'''demoGrid = [['X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X'],
            ['X', 'X', 0, 0, 0, 0, 0, 0, 0, 'X'],
            ['X', 0, 0, 0, 0, 0, 0, 0, 0, 'X'],
            ['X', 0, 'X', 'X', 'X', 'X', 'X', 'X', 0, 'X'],
            ['X', 0, 0, 0, 'X', 'X', 'X', 'X', 0, 'X'],
            ['X', 0, 'X', 0, 'X', 'X', 'X', 'X', 0, 'X'],
            ['X', 0, 'X', 0, 0, 0, 0, 0, 0, 'X'],
            ['X', 'X', 0, 0, 0, 0, 0, 'S', 'X', 'X'],
            ['X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X'],
            ['X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X']]'''


'''
Memory usage: 40.50 MB
Total time is :  12.108319997787476
Total distance travelled is:  47
Total number of expanded nodes is:  588
RAM Used (GB): 8.84760576
Total Cells to be colored :  36
[37, 47, 588, 12.108319997787476, 40.5]'''

'''demoGrid = [['X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X'],
            ['X', 'X', 'X', 0, 0, 0, 0, 0, 0, 'X'],
            ['X', 0, 0, 0, 0, 0, 0, 0, 0, 'X'],
            ['X', 'X', 0, 'X', 'X', 'X', 'X', 'X', 0, 'X'],
            ['X', 0, 0, 'X', 0, 'X', 'X', 'X', 0, 'X'],
            ['X', 0, 'X', 'X', 0, 'X', 'X', 'X', 0, 'X'],
            ['X', 0, 'X', 'X', "S", 0, 0, 0, 0, 'X'],
            ['X', 0, 0, 0, 0, 0, 0, 0, 'X', 'X'],
            ['X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X'],
            ['X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X']]'''


'''Memory usage: 40.73 MB
Total time is :  15.015022039413452
Total distance travelled is:  44
Total number of expanded nodes is:  655
RAM Used (GB): 8.80744448
Total Cells to be colored :  35
[36, 44, 655, 15.015022039413452, 40.7265625]'''



'''demoGrid = [["X","X","X","X","X","X","X","X","X","X"],
["X","X","X","X","X","X","X",0,0,"X"],
["X","X","X",0,0,"X",0,0,0,"X"],
["X","X","X",0,0,"X",0,0,"X","X"],
["X",0,0,0,0,0,0,0,0,"X"],
["X",0,"X",0,0,"X",0,0,0,"X"],
["X",0,"X","X",0,"X",0,0,0,"X"],
["X",0,"X","X",0,"X",0,"X",0,"X"],
["X",0,0,0,"S",0,0,"X","X","X"],
["X","X","X","X","X","X","X","X","X","X"]]'''

'''Memory usage: 40.02 MB
Total time is :  4.822933912277222
Total distance travelled is:  52
Total number of expanded nodes is:  378
RAM Used (GB): 8.81117184
Total Cells to be colored :  39
[40, 52, 378, 4.822933912277222, 40.0234375]'''


'''demoGrid = [['X', 'X', "X", 'X', 'X', 'X', 'X', 'X', 'X', 'X'],
            ['X', 'X', 0, 0, 0, "S", 0, 0, 0, 'X'],
            ['X', 'X', 0, 0, 0, 0, 0, 0, 0, 'X'],
            ['X', 'X', 0, 'X', 'X', 'X', 'X', 'X', 0, 'X'],
            ['X', 'X', 0, 0, 'X', 'X', 'X', 'X',0 , 'X'],
            ['X', 'X', 'X', 0, 'X', 'X', 'X', 'X', 0, 'X'],
            ['X', 'X', 'X', 0, 0, 0, 0, 0, 0, 'X'],
            ['X', 'X', 'X', 0, 0, 0, 0, 0, 'X', 'X'],
            ['X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X'],
            ['X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X']]'''


'''Memory usage: 41.45 MB
Total time is :  27.743979930877686
Total distance travelled is:  40
Total number of expanded nodes is:  884
RAM Used (GB): 9.157382144
Total Cells to be colored :  31
[32, 40, 884, 27.743979930877686, 41.44921875]'''


'''demoGrid = [['X', 'X', "X", 'X', 'X', 'X', 'X', 'X', 'X', 'X'],
            ['X', 'X', 0, 0, 0, "S", 0, 0, 0, 'X'],
            ['X', 'X', 0, 0, 0, 0, 0, 0, 0, 'X'],
            ['X', 'X', 0, 'X', 'X', 0, 'X', 'X', 'X', 'X'],
            ['X', 'X', 0, 0, 'X', 0, 'X', 'X',0 , 'X'],
            ['X', 'X', 'X', 0, 'X', 0, 'X', 'X', 0, 'X'],
            ['X', 'X', 'X', 0, 0, 0, 0, 0, 0, 'X'],
            ['X', 'X', 'X', 0, 0, 0, 0, 0, 'X', 'X'],
            ['X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X'],
            ['X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X']]'''
'''
Memory usage: 40.26 MB
Total time is :  9.509477853775024
Total distance travelled is:  42
Total number of expanded nodes is:  527
RAM Used (GB): 8.828719104
Total Cells to be colored :  33
[34, 42, 527, 9.509477853775024, 40.2578125]'''

'''demoGrid= [["X","X","X","X","X","X","X","X","X","X"],
            ["X",0,0,0,"X","X",0,"X","X","X"],
            ["X","X",0,0,0,"X",0,"X","X","X"],
            ["X",0,0,0,0,"X",0,0,"X","X"],
            ["X",0,0,0,0,"X",0,0,0,"X"],
            ["X",0,"X","S",0,"X",0,0,0,"X"],
            ["X",0,"X","X","X","X",0,0,0,"X"],
            ["X",0,"X","X","X","X",0,"X",0,"X"],
            ["X",0,0,0,0,0,0,"X",0,"X"],
            ["X","X","X","X","X","X","X","X","X","X"]]'''


'''DIFFICULT '''
'''demoGrid= [["X","X","X","X","X","X","X","X","X","X"],
["X",0,0,0,"X","X","X",0,0,"X"],
["X","X",0,0,0,"X",0,0,0,"X"],
["X",0,0,0,0,"X",0,0,"X","X"],
["X",0,0,0,0,"X",0,0,0,"X"],
["X",0,"X",0,0,"X",0,0,0,"X"],
["X",0,"X","X",0,"X",0,0,0,"X"],
["X",0,"X","X",0,"X",0,"X",0,"X"],
["X","S",0,0,0,0,0,"X",0,"X"],
["X","X","X","X","X","X","X","X","X","X"]]'''

'''
Memory usage: 45.51 MB
Total time is :  186.091726064682
Total distance travelled is:  61
Total number of expanded nodes is:  2370
RAM Used (GB): 8.89305088
Total Cells to be colored :  45
[46, 61, 2370, 186.091726064682, 45.51171875]'''

'''demoGrid= [["X","X","X","X","X","X","X","X","X","X"],
            ["X",0,0,0,"X","X","X","X","X","X"],
            ["X","X",0,0,0,"X","X","X","X","X"],
            ["X",0,0,0,0,"X",0,0,"X","X"],
            ["X",0,0,0,0,"X",0,0,0,"X"],
            ["X",0,"X",0,0,"X",0,0,0,"X"],
            ["X",0,"X","X",0,"X",0,0,0,"X"],
            ["X",0,"X","X",0,"X",0,"X",0,"X"],
            ["X","S",0,0,0,0,0,"X",0,"X"],
            ["X","X","X","X","X","X","X","X","X","X"]]'''

'''
Memory usage: 44.30 MB
Total time is :  129.5906240940094
Total distance travelled is:  55
Total number of expanded nodes is:  1953
RAM Used (GB): 8.847228928
Total Cells to be colored :  40
[41, 55, 1953, 129.5906240940094, 44.296875]
'''
'''demoGrid= [["X","X","X","X","X","X","X","X","X","X"],
            ["X",0,0,0,"X","X","X","X","X","X"],
            ["X","X",0,0,0,"X","X","X","X","X"],
            ["X",0,0,0,0,"X",0,0,"X","X"],
            ["X",0,0,0,0,"X",0,0,0,"X"],
            ["X",0,"X","S",0,0,0,0,0,"X"],
            ["X",0,"X","X","X","X",0,0,0,"X"],
            ["X",0,"X","X","X","X",0,"X",0,"X"],
            ["X",0,0,0,0,0,0,"X",0,"X"],
            ["X","X","X","X","X","X","X","X","X","X"]]'''

'''
Memory usage: 42.99 MB
Total time is :  62.19127178192139
Total distance travelled is:  50
Total number of expanded nodes is:  1271
RAM Used (GB): 8.77756416
Total Cells to be colored :  39
[40, 50, 1271, 62.19127178192139, 42.98828125]'''


'''demoGrid= [["X","X","X","X","X","X","X","X","X","X"],
            [0,0,0,0,"X","X","X","X","X","X"],
            ["X","X",0,0,0,"X","X","X","X","X"],
            ["X",0,0,0,0,"X",0,0,"X","X"],
            ["X",0,0,0,0,"X",0,0,0,"X"],
            ["X",0,"X","S",0,0,0,0,0,"X"],
            ["X",0,"X","X","X","X",0,0,0,"X"],
            ["X",0,"X","X","X","X",0,"X",0,"X"],
            ["X",0,0,0,0,0,0,"X",0,"X"],
            ["X","X","X","X","X","X","X","X","X","X"]]'''

'''
Memory usage: 13.47 MB
Total time is :  65.58482789993286
Total distance travelled is:  51
Total number of expanded nodes is:  1273
RAM Used (GB): 8.706666496
Total Cells to be colored :  40
[41, 51, 1273, 65.58482789993286, 13.47265625]
'''

'''demoGrid= [[0,0,"X","X","X","X","X","X","X","X"],
            ["X",0,0,0,"X","X","X","X","X","X"],
            ["X","X",0,0,0,"X","X","X","X","X"],
            ["X",0,0,0,0,"X",0,0,"X","X"],
            ["X",0,0,0,0,"X",0,0,0,"X"],
            ["X",0,"X","S",0,0,0,0,0,"X"],
            ["X",0,"X","X","X","X",0,0,0,"X"],
            ["X",0,"X","X","X","X",0,"X",0,"X"],
            ["X",0,0,0,0,0,0,"X",0,"X"],
            ["X","X","X","X","X","X","X","X","X","X"]]'''

'''Memory usage: 15.41 MB
Total time is :  134.34559607505798
Total distance travelled is:  52
Total number of expanded nodes is:  1902
RAM Used (GB): 8.534683648
Total Cells to be colored :  41
[42, 52, 1902, 134.34559607505798, 15.41015625]'''


# The demoGrid blocks above are sample mazes used for experiments. Python uses
# the last uncommented demoGrid definition, so comment/uncomment one grid at a
# time when testing a different puzzle.

# Create the initial search node, initialize the priority queue, and start timers.
initial_state = State(demoGrid, 0, None, None, None, 0)
frontier = []
heapq.heapify(frontier)
closed = {}
heapq.heappush(frontier, initial_state)
currentState = initial_state
starting_time = time.time()
number_of_expanded_nodes = 0
# Continue until there are no states left to explore.
while len(frontier) != 0:
    currentState = heapq.heappop(frontier)

    # Goal test: the maze is solved when no 0 cells remain.
    if (currentState.uncolored_cell_count == 0):
        break
    else:
        number_of_expanded_nodes += 1
        # print("------")
        # currentState.print_grid_snapshot()
        # print("------")
        # print("UNCOLORED ", currentState.uncolored_cell_count)
        # print("F: ",currentState.f)
        # print("Real cost: ",currentState.real_cost)
        # These flags tell whether a move in each direction is legal from the
        # current position. A legal move must travel at least one cell.
        path_on_right = False
        path_on_left = False
        path_on_up = False
        path_on_down = False

        cannot_go_right = False
        cannot_go_up = False
        cannot_go_down = False
        cannot_go_left = False

        # Start from the current agent coordinates before simulating a direction.
        i = currentState.agent_i
        j = currentState.agent_j
        distance = 0
        resulting_grid_state = copy.deepcopy(currentState.grid_snapshot)
        # Simulate sliding upward until a wall or board boundary is reached.
        while not cannot_go_up:
            if (i - 1 < 0 or demoGrid[i - 1][j] == "X"):
                cannot_go_up = True

            else:
                path_on_up = True
                # Move the agent one cell and mark the previous cell as colored.
                resulting_grid_state[i - 1][j] = "S"
                resulting_grid_state[i][j] = 1
                distance += 1
                i -= 1
        # If the upward slide moved at least one cell, create a successor.
        if (path_on_up):
            # Create the successor state produced by this move.
            x = State(resulting_grid_state, distance + currentState.real_cost, currentState, "UP", distance,
                      currentState.real_cost + distance)
            same_grid_found = False
            node_updated = False
            # If the same board is already in the frontier, keep the cheaper version.
            for state in frontier:
                if (str(state.grid_snapshot) == str(resulting_grid_state)):
                    same_grid_found = True
                    if (state.f > x.f):
                        state.f = x.f
                        state.real_cost = x.real_cost
                        state.parent_state = x.parent_state
                        state.grid_snapshot = x.grid_snapshot
                        node_updated = True
                        break
            if (not node_updated):
                # If the same board was already expanded, reopen it only when this path is cheaper.
                for state in closed:
                    if (str(state.grid_snapshot) == str(resulting_grid_state)):
                        same_grid_found = True
                        if (state.f > x.f):
                            state.f = x.f
                            state.real_cost = x.real_cost
                            state.parent_state = x.parent_state
                            state.grid_snapshot = x.grid_snapshot
                            frontier[state] = state.f
                            closed.pop(state)
                            node_updated = True
                            break
            # Add unseen successor states to the priority queue.
            if not same_grid_found and not node_updated:
                # frontier[x] = remaining_cells_to_be_colored+distance + currentState.cost
                # frontier[x] = x.cost
                heapq.heappush(frontier, x)

        i = currentState.agent_i
        j = currentState.agent_j
        distance = 0
        resulting_grid_state = copy.deepcopy(currentState.grid_snapshot)
        # Simulate sliding downward until a wall or board boundary is reached.
        while not cannot_go_down:
            if (i + 1 > len(demoGrid) - 1 or demoGrid[i + 1][j] == "X"):
                cannot_go_down = True

            else:
                path_on_down = True
                # Move the agent one cell and mark the previous cell as colored.
                resulting_grid_state[i + 1][j] = "S"
                resulting_grid_state[i][j] = 1
                distance += 1
                i += 1
        # If the downward slide moved at least one cell, create a successor.
        if (path_on_down):
            # Create the successor state produced by this move.
            x = State(resulting_grid_state, distance + currentState.real_cost, currentState, "DOWN", distance,
                      currentState.real_cost + distance)
            same_grid_found = False
            node_updated = False
            # If the same board is already in the frontier, keep the cheaper version.
            for state in frontier:
                if (str(state.grid_snapshot) == str(resulting_grid_state)):
                    same_grid_found = True
                    if (state.f > x.f):
                        state.f = x.f
                        state.real_cost = x.real_cost
                        state.parent_state = x.parent_state
                        state.grid_snapshot = x.grid_snapshot
                        node_updated = True
                        break
            # If the same board was already expanded, reopen it only when this path is cheaper.
            if (not node_updated):
                for state in closed:
                    if (str(state.grid_snapshot) == str(resulting_grid_state)):
                        same_grid_found = True
                        if (state.f > x.f):
                            state.f = x.f
                            state.real_cost = x.real_cost
                            state.parent_state = x.parent_state
                            state.grid_snapshot = x.grid_snapshot
                            frontier[state] = state.f
                            closed.pop(state)
                            node_updated = True
                            break
            # Add unseen successor states to the priority queue.
            if not same_grid_found and not node_updated:
                heapq.heappush(frontier, x)

        i = currentState.agent_i
        j = currentState.agent_j
        distance = 0
        resulting_grid_state = copy.deepcopy(currentState.grid_snapshot)
        # Simulate sliding right until a wall or board boundary is reached.
        while not cannot_go_right:
            if (j + 1 > len(demoGrid[0]) - 1):
                cannot_go_right = True
            elif (demoGrid[i][j + 1] == "X"):
                cannot_go_right = True
            else:
                path_on_right = True
                # Move the agent one cell and mark the previous cell as colored.
                resulting_grid_state[i][j + 1] = "S"
                resulting_grid_state[i][j] = 1
                distance += 1
                j += 1
        # If the right slide moved at least one cell, create a successor.
        if (path_on_right):
            # Create the successor state produced by this move.
            x = State(resulting_grid_state, distance + currentState.real_cost, currentState, "RIGHT", distance,
                      currentState.real_cost + distance)
            same_grid_found = False
            node_updated = False
            # If the same board is already in the frontier, keep the cheaper version.
            for state in frontier:
                if (str(state.grid_snapshot) == str(resulting_grid_state)):
                    same_grid_found = True
                    if (state.f > x.f):
                        state.f = x.f
                        state.real_cost = x.real_cost
                        state.parent_state = x.parent_state
                        state.grid_snapshot = x.grid_snapshot
                        node_updated = True
                        break
            # If the same board was already expanded, reopen it only when this path is cheaper.
            if (not node_updated):
                for state in closed:
                    if (str(state.grid_snapshot) == str(resulting_grid_state)):
                        same_grid_found = True
                        if (state.f > x.f):
                            state.f = x.f
                            state.real_cost = x.real_cost
                            state.parent_state = x.parent_state
                            state.grid_snapshot = x.grid_snapshot
                            frontier[state] = state.f
                            closed.pop(state)
                            node_updated = True
                            break
            # Add unseen successor states to the priority queue.
            if not same_grid_found and not node_updated:
                heapq.heappush(frontier, x)

        i = currentState.agent_i
        j = currentState.agent_j
        distance = 0
        resulting_grid_state = copy.deepcopy(currentState.grid_snapshot)
        # Simulate sliding left until a wall or board boundary is reached.
        while not cannot_go_left:
            if (j - 1 < 0 or demoGrid[i][j - 1] == "X"):
                cannot_go_left = True

            else:
                path_on_left = True
                # Move the agent one cell and mark the previous cell as colored.
                resulting_grid_state[i][j - 1] = "S"
                resulting_grid_state[i][j] = 1
                distance += 1
                j -= 1
        # If the left slide moved at least one cell, create a successor.
        if (path_on_left):
            # Create the successor state produced by this move.
            x = State(resulting_grid_state, distance + currentState.real_cost, currentState, "LEFT", distance,
                      currentState.real_cost + distance)
            same_grid_found = False
            node_updated = False
            # If the same board is already in the frontier, keep the cheaper version.
            for state in frontier:
                if (str(state.grid_snapshot) == str(resulting_grid_state)):
                    same_grid_found = True
                    if (state.f > x.f):
                        state.f = x.f
                        state.real_cost = x.real_cost
                        state.parent_state = x.parent_state
                        state.grid_snapshot = x.grid_snapshot
                        node_updated = True
                        break
            # If the same board was already expanded, reopen it only when this path is cheaper.
            if (not node_updated):
                for state in closed:
                    if (str(state.grid_snapshot) == str(resulting_grid_state)):
                        same_grid_found = True
                        if (state.f > x.f):
                            state.f = x.f
                            state.real_cost = x.real_cost
                            state.parent_state = x.parent_state
                            state.grid_snapshot = x.grid_snapshot
                            frontier[state] = state.f
                            closed.pop(state)
                            node_updated = True
                            break

            # Add unseen successor states to the priority queue.
            if not same_grid_found and not node_updated:
                heapq.heappush(frontier, x)

        # Mark the current state as expanded so duplicate states can be filtered later.
        closed[currentState] = currentState.f


finishing_time = time.time()
memory_usage_bytes = psutil.Process().memory_info().rss
memory_usage_mb = memory_usage_bytes / (1024 * 1024)
temp_state = copy.deepcopy(currentState)

temp_state_2 = copy.deepcopy(currentState)

currentState.print_grid_snapshot()
print("UNCOLORED ", currentState.uncolored_cell_count)
print("F: ", currentState.f)
print("Real cost: ", currentState.real_cost)
print()
print()
print()
print()

# Reconstruct and print the board sequence by following parent pointers backward.
move_count = 0
while currentState.parent_state != None:
    currentState.print_grid_snapshot()
    print("------")
    move_count += 1

    currentState = currentState.parent_state
initial_state.print_grid_snapshot()
print()

# Print the move directions that produced the final solution path.
while temp_state.parent_state != None:
    print(temp_state.coming_from)
    print("---")

    temp_state = temp_state.parent_state


# Print runtime, path-cost, expansion-count, and memory metrics.
print(f"Memory usage: {memory_usage_mb:.2f} MB")
print("Total time is : ", finishing_time - starting_time)
print("Total distance travelled is: ",temp_state_2.real_cost)
print("Total number of expanded nodes is: ", number_of_expanded_nodes)
print('RAM Used (GB):', psutil.virtual_memory()[3]/1000000000)
print("Total Cells to be colored : ",initial_state.uncolored_cell_count )
infoList =[]
infoList.append(initial_state.uncolored_cell_count + 1)
infoList.append(temp_state_2.real_cost)
infoList.append(number_of_expanded_nodes)
infoList.append(finishing_time - starting_time)
infoList.append(memory_usage_mb)
print(infoList)
