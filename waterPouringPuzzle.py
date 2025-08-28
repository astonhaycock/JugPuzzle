
initial_state = [8, 0, 0]

container_stoarge = [8,5,3]

goal_state = [4, 4, 0]



def pouring(current_state,bottle_source, bottle_desitination):


    desitination_container_space = container_stoarge[bottle_desitination] - current_state[bottle_desitination]

    if(desitination_container_space == 0):
        return current_state
    
    
    left_over = desitination_container_space - current_state[bottle_source]


    if(left_over < 0):
        current_state[bottle_source] = abs(left_over)
        current_state[bottle_desitination] = container_stoarge[bottle_desitination]


    return current_state




    


def bfs(graph, node):

    visited = []

    queue = []


    visited.append(node)

    queue.append(node)

    while(queue):
        s = queue.pop(0)
        print(s, end = " ")

        for n in graph[s]:
            if n not in visited:
                visited.append(n)
                queue.append(n)



