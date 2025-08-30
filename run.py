from search_core import bfs, ids
import sys





def default():
    

    initial_state = [8, 0, 0]
    goal_state = [4, 4, 0]
    container_storage = [8, 5, 3]
    print("\n\n\n")
    print("\n--------------------------------\n")

    path_solution, soultion_cost, depth, nodes_generated, nodes_expanded, max_frontier, moves_actions = bfs(initial_state, goal_state, container_storage)
    print("Domain: Water Pouring Puzzle | Algorithm: BFS")
    print(f'solution_cost: {soultion_cost} | Depth: {depth}')
    print(f'nodes_generated: {nodes_generated} | nodes_expanded: {nodes_expanded} | max_frontier: {max_frontier}')
    for i in range(len(path_solution) -1):
        print(f'current path: {path_solution[i]} => {moves_actions[i]} => {path_solution[i+1]}')
    print(f'Goal state Reached: {goal_state} in {soultion_cost} steps')

    print("\n--------------------------------\n")

    path_solution, soultion_cost, depth, nodes_generated, nodes_expanded, max_frontier, moves_actions = ids(initial_state, goal_state, container_storage)
    print("Domain: Water Pouring Puzzle | Algorithm: IDS")
    print(f'solution_cost: {soultion_cost} | Depth: {depth}')
    print(f'nodes_generated: {nodes_generated} | nodes_expanded: {nodes_expanded} | max_frontier: {max_frontier}')
    for i in range(len(path_solution) -1):
        print(f'current path: {path_solution[i]} => {moves_actions[0][i]} => {path_solution[i+1]}')
    print(f'Goal state Reached: {goal_state} in {soultion_cost} steps')

def bfs_with_arguments(initial_state, goal_state, container_storage):
    path_solution, soultion_cost, depth, nodes_generated, nodes_expanded, max_frontier, moves_actions = bfs(initial_state, goal_state, container_storage)
    print("Domain: Water Pouring Puzzle | Algorithm: BFS")
    print(f'solution_cost: {soultion_cost} | Depth: {depth}')
    print(f'nodes_generated: {nodes_generated} | nodes_expanded: {nodes_expanded} | max_frontier: {max_frontier}')
    for i in range(len(path_solution) -1):
        print(f'current path: {path_solution[i]} => {moves_actions[i]} => {path_solution[i+1]}')
    print(f'Goal state Reached: {goal_state} in {soultion_cost} steps')

def ids_with_arguments(initial_state, goal_state, container_storage):
    path_solution, soultion_cost, depth, nodes_generated, nodes_expanded, max_frontier, moves_actions = ids(initial_state, goal_state, container_storage)
    print("Domain: Water Pouring Puzzle | Algorithm: IDS")
    print(f'solution_cost: {soultion_cost} | Depth: {depth}')
    print(f'nodes_generated: {nodes_generated} | nodes_expanded: {nodes_expanded} | max_frontier: {max_frontier}')
    for i in range(len(path_solution) -1):
        print(f'current path: {path_solution[i]} => {moves_actions[0][i]} => {path_solution[i+1]}')
    print(f'Goal state Reached: {goal_state} in {soultion_cost} steps')


def clean_arguments(arg_string):
    digits = list(arg_string)
    return [int(digit) for digit in digits]



if __name__ == "__main__":
    # arguments: python run.py <algorithm> <initial_state> <goal_state> <container_storage>
    # example: python3 run.py bfs "800" "440" "853"

    if len(sys.argv) == 1:
        print("no arguments provided, running both algorithm with default settings")
        default()
    elif len(sys.argv) == 5:  # Check if we have all 4 arguments + script name

        initial_state = clean_arguments(sys.argv[2])
        goal_state = clean_arguments(sys.argv[3])
        container_storage = clean_arguments(sys.argv[4]) 
        print("running with arguments: ", sys.argv[1], " ", initial_state, " ", goal_state, " ", container_storage)


        # Convert string arguments to lists
        try:

            
            if sys.argv[1] == 'bfs':
                bfs_with_arguments(initial_state, goal_state, container_storage)
            elif sys.argv[1] == 'ids':
                ids_with_arguments(initial_state, goal_state, container_storage)

            elif sys.argv[1] == 'both':
                bfs_with_arguments(initial_state, goal_state, container_storage)
                ids_with_arguments(initial_state, goal_state, container_storage)
            else:
                print("Invalid algorithm. Use 'bfs' or 'ids'")
                print("Running with default settings...")
                default()
        except (ValueError, SyntaxError):
            print("Invalid state format. Use format like '8,0,0'")
            print("Running with default settings...")
            default()
    else:
        print("Incorrect number of arguments!")
        print("Usage: python run.py <algorithm> <initial_state> <goal_state> <container_storage>")
        print("Example: python run.py bfs '800' '440' '853'")
        print("Running with default settings...")
        default()