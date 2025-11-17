Parking Lot Puzzle Solver 🅿️🚗
Overview

This Python program simulates a 2x3 parking lot puzzle, where cars must be moved into available parking spaces using a small elevator/platform ("E"). The program finds a sequence of moves that parks all cars efficiently.

It demonstrates state-space search using:

DFS (Depth-First Search)

BFS (Breadth-First Search)

Best-First Search

Parking Lot Layout
+-------+-------+
|   5   |   6   |
+-------+-------+
|   4   |   3   |
+-------+-------+
|   1   |   2   |
+-------+-------+
    ^
 entrance


Cars enter from space 1.

Each space can move cars to its neighbors only.

Initial State Example
Outside Cars: 3
Entry Platform (E): empty
Space 2: P1 NO
Space 3: P2 NO
Space 4: P3 NO
Space 5: P4 NO
Space 6: P5 NO


'YES' / 'NO' indicates if a space is occupied.

Cars outside are waiting to enter the parking lot.

How It Works

State Representation – Python list representing cars outside and spaces inside.

Operators – Functions that move cars or the platform:

enter() – Moves a car into the entry space.

neighbour1/2/3() – Moves the platform to neighboring spaces.

Child Generation – find_children(state) produces all possible next states.

Search Algorithm – find_solution() explores states according to chosen method (DFS, BFS, BestFS).

Goal Check – is_goal_state(state) returns True when all cars are parked.

Usage

Clone or download the repository:

git clone <your-repo-url>
cd parking-lot-solver


Run the program:

python parking_solver.py


Choose search method in main():

method = 'DFS'      # Depth-First Search
method = 'BFS'      # Breadth-First Search
method = 'BestFS'   # Best-First Search

Example Output
____BEGIN SEARCHING____
_GOAL_FOUND_
[[3, ['E', 'NO'], ['P1', 'NO'], ...], [...], ...]


The output shows the sequence of moves and final parking configuration.

Features

Visualizes state-space search in a parking puzzle.

Supports multiple search strategies.

Prevents cycles by tracking visited states.

Dependencies

Python 3.x

Standard libraries (copy, sys)

Authors

Papapanagiotou Georgia
Papageorgiou Georgios

Educational project demonstrating search algorithms and problem-solving in Python.