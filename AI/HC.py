import random

def objective_function(x):
    
    return -x**2 + 4*x

def hill_climb(start, step_size=0.1, max_iterations=100):
    current = start
    for i in range(max_iterations):
        
        left = current - step_size
        right = current + step_size

        if objective_function(left) > objective_function(current):
            current = left
        elif objective_function(right) > objective_function(current):
            current = right
        else:
            break 

    return current, objective_function(current)


start_point = random.uniform(0, 4)
best_x, best_value = hill_climb(start_point)

print(f"Best x: {best_x:.2f}, Best value: {best_value:.2f}")
