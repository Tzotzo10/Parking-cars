import copy
import sys

sys.setrecursionlimit(10**6)  # Increase recursion limit for deep searches

# **** Parking Spaces Diagram (2x3 lot)
#   +-------+-------+
#   |   5   |   6   |
#   +-------+-------+
#   |   4   |   3   |
#   +-------+-------+
#   |   1   |   2   |
#   +-------+-------+
#       ^
#    entrance

# Graph representation of parking spaces (neighbors)
spaces = {
    1: [2, 4],
    2: [1, 3],
    3: [2, 4, 6],
    4: [1, 3, 5],
    5: [4, 6],
    6: [3, 5],
}

# **** Initial Parking State
# state = [cars outside, space1, space2, ..., space6]
state = [
    3,                  # 3 cars waiting outside
    ['E', 'NO'],        # entry space (elevator/platform)
    ['P1', 'NO'],       # parked car P1 or empty
    ['P2', 'NO'],
    ['P3', 'NO'],
    ['P4', 'NO'],
    ['P5', 'NO']
]

# Move a car from outside into entry space
def enter(state):
    if state[0] != 0 and state[1][0][0] == 'P' and state[1][1] == 'NO':
        new_state = [state[0] - 1] + [[state[1][0], 'YES']] + state[2:]
        return new_state

# Swap two elements in a state list
def swap(state_l, i, j):
    state_l[i], state_l[j] = state_l[j], state_l[i]
    return state_l

# Move elevator/platform "E" to neighboring spaces
def neighbour1(state):
    elem = ['E', 'NO']
    i = state.index(elem) if elem in state else -1
    if i >= 0:
        swap(state, i, spaces[i][0])
        return state

def neighbour2(state):
    elem = ['E', 'NO']
    i = state.index(elem) if elem in state else -1
    if i >= 0:
        swap(state, i, spaces[i][1])
        return state

def neighbour3(state):
    elem = ['E', 'NO']
    i = state.index(elem) if elem in state else -1
    if len(spaces[i]) == 3 and i >= 0:
        swap(state, i, spaces[i][2])
        return state

# Generate all possible children (next states) from current state
def find_children(state):
    children = []

    enter_state = copy.deepcopy(state)
    enter_child = enter(enter_state)

    tr1_state = copy.deepcopy(state)
    tr1_child = neighbour1(tr1_state)

    tr2_state = copy.deepcopy(state)
    tr2_child = neighbour2(tr2_state)

    tr3_state = copy.deepcopy(state)
    tr3_child = neighbour3(tr3_state)

    if tr1_child is not None: 
        children.append(tr1_child)
    if tr2_child is not None:
        children.append(tr2_child)
    if tr3_child is not None:
        children.append(tr3_child)
    if enter_child is not None: 
        children.append(enter_child)

    return children

# Initialize the front for search
def make_front(state):
    return [state]

# Expand the front depending on the search method
def expand_front(front, method):
    if method == 'DFS':
        if front:
            print("Front:", front)
            node = front.pop(0)
            for child in find_children(node):
                front.insert(0, child)
    elif method == 'BFS':
        if front:
            print("Front:", front)
            node = front.pop(0)
            for child in find_children(node):
                front.append(child)
    elif method == 'BestFS':
        if front:
            print("Front:", front)
            node = front.pop(0)
            for child in find_children(node):
                front.append(child)
            front.sort(key=lambda x: x[0])  # sort by number of cars waiting
    return front

# Initialize queue of paths
def make_queue(state):
    return [[state]]

# Extend queue based on algorithm
def extend_queue(queue, method):
    if method == 'DFS':
        print("Queue:", queue)
        node = queue.pop(0)
        queue_copy = copy.deepcopy(queue)
        children = find_children(node[-1])
        for child in children:
            path = copy.deepcopy(node)
            path.append(child)
            queue_copy.insert(0, path)
    elif method == 'BFS':
        print("Queue:", queue)
        node = queue.pop(0)
        queue_copy = copy.deepcopy(queue)
        children = find_children(node[-1])
        for child in children:
            path = copy.deepcopy(node)
            path.append(child)
            queue_copy.append(path)
    elif method == 'BestFS':
        print("Queue:", queue)
        node = queue.pop(0)
        queue_copy = copy.deepcopy(queue)
        for child in find_children(node[-1]):
            path = copy.deepcopy(node)
            path.append(child)
            queue_copy.append(path)
        queue_copy.sort(key=lambda x: x[-1][0])  # sort by cars remaining
    return queue_copy

# Check if the current state is goal (all cars parked)
def is_goal_state(state):
    return state[0] == 0

# Recursive search
def find_solution(front, queue, closed, method):
    if not front:
        print('_NO_SOLUTION_FOUND_')
    elif front[0] in closed:
        new_front = copy.deepcopy(front)
        new_front.pop(0)
        new_queue = copy.deepcopy(queue)
        new_queue.pop(0)
        find_solution(new_front, new_queue, closed, method)
    elif is_goal_state(front[0]):
        print('_GOAL_FOUND_')
        print(queue[0])
    else:
        closed.append(front[0])
        front_copy = copy.deepcopy(front)
        front_children = expand_front(front_copy, method)
        queue_copy = copy.deepcopy(queue)
        queue_children = extend_queue(queue_copy, method)
        closed_copy = copy.deepcopy(closed)
        find_solution(front_children, queue_children, closed_copy, method)

# Main execution
def main():
    initial_state = state
    method = 'BestFS'  # options: 'DFS', 'BFS', 'BestFS'
    print('____BEGIN SEARCHING____')
    find_solution(make_front(initial_state), make_queue(initial_state), [], method)

if __name__ == "__main__":
    main()