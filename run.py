from search_core import bfs, ids


initial_state = [8, 0, 0]
container_storage = [8, 5, 3]
goal_state = [4, 4, 0]





def main():
    # path_solution, soultion_cost, depth, nodes_generated, nodes_expanded, max_frontier = bfs(initial_state, goal_state)
    path_solution, soultion_cost, depth, nodes_generated, nodes_expanded, max_frontier = ids(initial_state, goal_state)


    print("Domain: Water Pouring Puzzle | Algorithm: IDS")
    print(f'solution_cost: {soultion_cost} | Depth: {depth}')
    print(f'nodes_generated: {nodes_generated} | nodes_expanded: {nodes_expanded} | max_frontier: {max_frontier}')
    for i in range(len(path_solution)):
        print(f'Step {i}: {path_solution[i]}')

main()