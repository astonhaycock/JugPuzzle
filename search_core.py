from jugs import *

def bfs(initial_state, goal_state, container_storage):
    visited = set()
    queue = [(initial_state, [], [])]  # (state, path, moves)
    visited.add(tuple(initial_state))

    nodes_generated = 1
    nodes_expanded = 0
    max_frontier = 1
    depth = 0
    solution_cost = 0
    path_solution = []
    moves_solution = []

    while queue:
        current_state, path, moves = queue.pop(0)
        nodes_expanded += 1

        if goal_test(current_state, goal_state):
            path_solution = [initial_state] + path
            moves_solution = moves
            solution_cost = len(path)
            depth = solution_cost
            return path_solution, solution_cost, depth, nodes_generated, nodes_expanded, max_frontier, moves_solution

        for next_state_tuple in transition_model(current_state, container_storage):
            next_state = next_state_tuple[0]  # Extract state
            next_action = next_state_tuple[1]  # Extract action
            next_state_tuple_for_visited = tuple(next_state)
            
            if next_state_tuple_for_visited not in visited:
                visited.add(next_state_tuple_for_visited)
                new_path = path + [next_state]
                new_moves = moves + [next_action]
                queue.append((next_state, new_path, new_moves))
                nodes_generated += 1

        max_frontier = max(max_frontier, len(queue))

    print("No solution found!")
    return None

def ids(initial_state, goal_state, container_storage):
    depth_limit = 0
    while True:

        stack = [(initial_state, [], [])]

        nodes_generated = 1
        nodes_expanded  = 0
        max_frontier    = 1
        depth           = 0
        soultion_cost   = 0
        path_solution   = []
        moves = []
        

        

        while stack:
            current_state, path, moves_actions = stack.pop()
            nodes_expanded += 1

            if goal_test(current_state, goal_state):
                path_solution = [initial_state] + path
                moves_actions = [moves_actions] + moves_actions
                soultion_cost = len(path)
                depth = soultion_cost
                return path_solution, soultion_cost, depth, nodes_generated, nodes_expanded, max_frontier, moves_actions

            if len(path) >= depth_limit:
                continue

            for next_state_tuple in transition_model(current_state, container_storage):
                next_state = next_state_tuple[0]
                next_action = next_state_tuple[1]
                
                # Check if this state is already in our current path (prevents cycles)
                if next_state not in path:
                    new_path = path + [next_state]
                    moves = moves + [next_action]
                    stack.append((next_state, new_path, moves))
                    nodes_generated += 1
            max_frontier = max(max_frontier, len(stack))
            
        depth_limit += 1
        if depth_limit > 1000:
            print("Max Depth Limit hit No solution found!")
            return None








