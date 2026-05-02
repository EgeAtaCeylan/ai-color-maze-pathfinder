# 🎨 AI Color Maze Path Finder

![Python](https://img.shields.io/badge/Python-3.x-blue)
![AI Search](https://img.shields.io/badge/AI-Search-green)
![Uniform Cost Search](https://img.shields.io/badge/UCS-Uniform%20Cost%20Search-orange)
![A* Search](https://img.shields.io/badge/A%2A-Heuristic%20Search-purple)

## 📌 Overview

This project solves the **Color Maze** puzzle using two classical Artificial Intelligence search strategies:

- **Uniform Cost Search (UCS)**
- **A\* Search**

The puzzle is represented as a rectangular grid. The agent starts from a single cell and can move in four cardinal directions: **up**, **down**, **left**, and **right**. Once a direction is chosen, the agent keeps moving in that direction until it reaches a wall or the edge of the board. Every cell passed by the agent becomes colored.

The objective is to color every reachable uncolored cell while minimizing the **total distance traveled** by the agent.

## 🧩 Maze Representation

The maze is represented as a 2D Python list.

| Symbol | Meaning |
|---|---|
| `X` | Wall / blocked cell |
| `0` | Uncolored cell that must be visited |
| `1` | Colored cell |
| `S` | Current agent position |

Example:

```python
demoGrid = [
    ["X", "X", "X", "X", "X"],
    ["X",  0,   0,   0,  "X"],
    ["X",  0,  "S",  0,  "X"],
    ["X",  0,   0,   0,  "X"],
    ["X", "X", "X", "X", "X"]
]
```

## 🧠 Search Problem Formulation

| Component | Description |
|---|---|
| **Initial State** | The starting grid snapshot containing the initial position of the agent. |
| **State** | A full grid snapshot containing walls, colored cells, uncolored cells, and the current agent position. |
| **Actions** | Move `UP`, `DOWN`, `LEFT`, or `RIGHT` if movement in that direction is possible. |
| **Successor Function** | Slides the agent in the selected direction until it reaches a wall or boundary, coloring all traversed cells. |
| **Goal Test** | The puzzle is solved when there are no remaining `0` cells. |
| **Step Cost** | The number of cells traveled during one slide movement. |
| **Path Cost** | The total distance traveled from the initial state to the current state. |

## 🚀 Implemented Algorithms

### 1. Uniform Cost Search

`UCS_solver.py` implements Uniform Cost Search.

UCS expands the state with the lowest accumulated path cost first. In this project, the accumulated cost is the total distance traveled by the agent.

```python
def __lt__(self, other):
    return self.real_cost < other.real_cost
```

This makes the priority queue order states by `real_cost`, which allows UCS to find the lowest-cost solution when all step costs are positive.

### 2. A* Search

`A*_solver.py` implements A* Search.

A* evaluates each state using:

```text
f(n) = g(n) + h(n)
```

Where:

| Term | Meaning |
|---|---|
| `g(n)` | Real distance traveled so far |
| `h(n)` | Estimated remaining cost |
| `f(n)` | Priority value used in the frontier |

The heuristic used in this project is:

```text
h(n) = number of remaining uncolored cells
```

This heuristic is admissible because each remaining uncolored cell must be passed over at least once before the puzzle can be solved. Therefore, the heuristic does not overestimate the remaining cost.

## 🏗️ Project Flow

```mermaid
flowchart TD
    A[Input Maze Grid] --> B[Create Initial State]
    B --> C[Push Initial State into Priority Queue]
    C --> D[Pop Best State from Frontier]
    D --> E{All 0 Cells Colored?}
    E -- Yes --> F[Print Final Grid, Path, and Metrics]
    E -- No --> G[Generate Successors]
    G --> H[Try UP, DOWN, LEFT, RIGHT]
    H --> I[Slide Until Wall or Boundary]
    I --> J[Color Traversed Cells]
    J --> K[Compute Step Cost]
    K --> L[Update Frontier / Closed Set]
    L --> D
```

## 🧱 Design Choices

### Full Grid Snapshot as State

Each state stores the entire maze configuration instead of only storing the agent coordinates. This makes it easy to track which cells are already colored and which cells still need to be visited.

### Parent Pointers for Path Reconstruction

Each state stores a reference to its parent state. After the goal is reached, the program can trace backward through these parent links to reconstruct the solution path.

### Priority Queue Frontier

Both algorithms use Python's `heapq` module for the frontier.

- UCS prioritizes states by total traveled distance.
- A* prioritizes states by `real_cost + heuristic`.

### Direction-Based Successor Generation

For every expanded state, the program attempts four movement directions. Each movement continues until the agent hits a wall or board boundary, matching the rules of the Color Maze puzzle.

### Experimental Difficulty Levels

Difficulty was categorized based on the number of expanded nodes, because expanded nodes strongly affect runtime.

| Expanded Nodes | Difficulty |
|---:|---|
| `< 100` | Easy |
| `100 - 1000` | Medium |
| `> 1000` | Difficult |

## 📊 Experimental Observations

The experimental results compare UCS and A* across easy, medium, and difficult maze instances.

Main observations:

- Both algorithms found solutions with the same total path distance for the tested mazes.
- A* generally expanded fewer nodes than UCS.
- A* generally reached the solution faster because the heuristic guides the search toward states closer to the goal.
- UCS explores based only on the distance already traveled, so it may expand more states before reaching the goal.
- As the maze becomes more difficult, the number of expanded nodes becomes the main factor affecting runtime.

Representative result pattern:

| Difficulty | UCS Behavior | A* Behavior |
|---|---|---|
| Easy | Solves quickly with few expanded nodes | Also solves quickly, often with fewer expanded nodes |
| Medium | Expands noticeably more states | Uses heuristic guidance to reduce expansion |
| Difficult | Runtime increases significantly | Still expensive, but usually more scalable than UCS |

## 📁 Project Structure

```text
./
├── A*_solver.py
├── UCS_solver.py
```

| File | Description |
|---|---|
| `UCS_solver.py` | Uniform Cost Search implementation for solving the Color Maze puzzle. |
| `A*_solver.py` | A* Search implementation using the remaining uncolored cell count as the heuristic. |

## ⚙️ How to Run

This project uses Python and the `psutil` package for memory reporting.

### 1. Open the Project Folder

Download or open the folder on your computer, then open a terminal inside that folder.

### 2. Install the Required Package

```bash
pip install psutil
```

or:

```bash
pip3 install psutil
```

### 3. Run Uniform Cost Search

```bash
python UCS_solver.py
```

or:

```bash
python3 UCS_solver.py
```

### 4. Run A* Search

```bash
python "A*_solver.py"
```

or:

```bash
python3 "A*_solver.py"
```

> The A* filename contains `*`, so keeping the filename inside quotes is recommended when running it from the terminal.

## 🧪 Changing the Maze

To test another maze, edit the `demoGrid` variable inside the Python file.

Rules:

- Use `X` for walls.
- Use `0` for cells that need to be colored.
- Use `S` for the starting agent position.
- Keep exactly one `S` in the grid.
- Make sure only one `demoGrid` definition is active at a time.

Example:

```python
demoGrid = [
    ["X", "X", "X", "X", "X"],
    ["X",  0,   0,   0,  "X"],
    ["X",  0,  "S",  0,  "X"],
    ["X",  0,   0,   0,  "X"],
    ["X", "X", "X", "X", "X"]
]
```

## 📤 Output

The program prints:

- The final maze state
- Number of uncolored cells remaining
- Final `f` value
- Real path cost
- Solution path board states
- Move directions
- Memory usage
- Total runtime
- Total distance traveled
- Number of expanded nodes
- Total number of cells that needed coloring

> **Note:** The printed board sequence and move directions are reconstructed by following each state’s parent pointer backward from the goal state to the initial state.  
> Because of this, the displayed solution path appears in reverse order.
>
> For example, if the printed moves are:
>
> ```text
> DOWN
> ---
> UP
> ---
> RIGHT
> ---
> ```
>
> then the actual move order from the initial state to the goal state is:
>
> ```text
> RIGHT
> UP
> DOWN
> ```

Example output format:

```text
X X X X X X X X X X 
X X X X X X X X X X 
X X X X X X X X X X 
X X X X X X X X X X 
X X X X 1 X X X X X 
X X X 1 1 X X X X X 
X X X X 1 X X X X X 
X X X X S X X X X X 
X X X X X X X X X X 
X X X X X X X X X X 
------
X X X X X X X X X X 
X X X X X X X X X X 
X X X X X X X X X X 
X X X X X X X X X X 
X X X X S X X X X X 
X X X 1 1 X X X X X 
X X X X 0 X X X X X 
X X X X 0 X X X X X 
X X X X X X X X X X 
X X X X X X X X X X 
------
DOWN
---
UP
---
RIGHT
---

Memory usage: 40.50 MB
Total time is : 12.1083
Total distance travelled is: 47
Total number of expanded nodes is: 588
RAM Used (GB): 8.8476
Total Cells to be colored : 36
```

## ✅ Key Features

- Implements two foundational AI search algorithms.
- Models a puzzle as a formal state-space search problem.
- Tracks cost, parent states, move direction, and expanded node count.
- Uses a priority queue for efficient frontier management.
- Compares uninformed and informed search behavior.
- Reports runtime and memory usage for experimental analysis.

## 🔮 Possible Improvements

- Add command-line input for choosing mazes without editing the source code.
- Export solution paths into a separate output file for easier comparison.

## 🧾 Summary

This project demonstrates how classical AI search algorithms can be applied to a grid-based puzzle. UCS guarantees lowest-cost search by expanding states based on traveled distance, while A* improves scalability by adding heuristic guidance. The implementation shows how state modeling, successor generation, path reconstruction, and experimental performance tracking work together in a complete search-based puzzle solver.
