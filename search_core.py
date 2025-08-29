from jugs import *

def bfs(initial_state, goal_state):
    
    visited = set()
    queue = [(initial_state, [])]
    visited.add(tuple(initial_state))

    nodes_generated = 1
    nodes_expanded  = 0
    max_frontier    = 1
    depth           = 0
    soultion_cost   = 0
    path_solution   = []

    while queue:
        current_state, path = queue.pop(0)
        nodes_expanded += 1

        if current_state == goal_state:
            path_solution = [initial_state] + path
            soultion_cost = len(path)
            depth = soultion_cost
            return path_solution, soultion_cost, depth, nodes_generated, nodes_expanded, max_frontier

        for next_state in explore_neighbors(current_state):
            next_state_tuple = tuple(next_state)
            if next_state_tuple not in visited:
                visited.add(next_state_tuple)
                new_path = path + [next_state]
                queue.append((next_state, new_path))
                nodes_generated += 1

        max_frontier = max(max_frontier, len(queue))


    print("No solution found!")
    return None


def ids(initial_state, goal_state):
    depth_limit = 0
    while True:

        stack = [(initial_state, [])]

        nodes_generated = 1
        nodes_expanded  = 0
        max_frontier    = 1
        depth           = 0
        soultion_cost   = 0
        path_solution   = []

        

        while stack:
            current_state, path = stack.pop()
            nodes_expanded += 1

            if current_state == goal_state:
                path_solution = [initial_state] + path
                soultion_cost = len(path)
                depth = soultion_cost
                return path_solution, soultion_cost, depth, nodes_generated, nodes_expanded, max_frontier

            if len(path) >= depth_limit:
                continue

            for next_state in explore_neighbors(current_state):
                next_state_tuple = tuple(next_state)
                if next_state not in path:
                    new_path = path + [next_state]
                    stack.append((next_state, new_path))
                    nodes_generated += 1

            max_frontier = max(max_frontier, len(stack))
            
        depth_limit += 1
        if depth_limit > 1000:
            print("Max Depth Limit hit No solution found!")
            return None








