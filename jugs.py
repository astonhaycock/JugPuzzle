

def action(current_state, bottle_source, bottle_destination, container_storage):
    new_state = list(current_state)
    destination_container_space = container_storage[bottle_destination] - current_state[bottle_destination]

    if destination_container_space == 0:
        return new_state
    
    source_amount = current_state[bottle_source]
    amount_to_pour = min(source_amount, destination_container_space)
    
    if amount_to_pour > 0:
        new_state[bottle_source] = source_amount - amount_to_pour
        new_state[bottle_destination] = current_state[bottle_destination] + amount_to_pour
    
    return new_state

def transition_model(current_state, container_storage):
    next_states = []

    for source in range(3):

        for dest in range(3):

            if source != dest:
                new_state = action(current_state, source, dest, container_storage)
                
                if new_state != current_state:
                    next_states.append([new_state, f"pour {source}->{dest}"])

    return next_states


def goal_test(state, goal_state):
    return state == goal_state


