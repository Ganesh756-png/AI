from collections import deque

def is_goal(state, target):
    return target in state

def get_next_states(state, a_cap, b_cap):
    a, b = state
    return [
        (a_cap, b),            
        (a, b_cap),            
        (0, b),                
        (a, 0),                
        (max(0, a - (b_cap - b)), min(b_cap, b + a)),  
        (min(a_cap, a + b), max(0, b - (a_cap - a)))   
    ]

def water_jug_solver(a_cap, b_cap, target):
    visited = set()
    queue = deque()
    queue.append(((0, 0), [])) 

    while queue:
        (a, b), path = queue.popleft()
        if (a, b) in visited:
            continue
        visited.add((a, b))
        path = path + [(a, b)]

        if is_goal((a, b), target):
            return path

        for next_state in get_next_states((a, b), a_cap, b_cap):
            if next_state not in visited:
                queue.append((next_state, path))

    return None


solution = water_jug_solver(4, 3, 2)
if solution:
    print("Steps to reach goal:")
    for step in solution:
        print(f"Jug A: {step[0]}L, Jug B: {step[1]}L")
else:
    print("No solution found.")
