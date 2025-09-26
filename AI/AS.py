def astar_1d(path, start, goal):
    open_set = [start]
    came_from = {}
    g_score = {start: 0}
    f_score = {start: abs(goal - start)}

    while open_set:
        current = min(open_set, key=lambda x: f_score.get(x, float('inf')))
        if current == goal:
            # Reconstruct path
            final_path = []
            while current in came_from:
                final_path.append(current)
                current = came_from[current]
            final_path.append(start)
            return final_path[::-1]

        open_set.remove(current)
        for neighbor in [current - 1, current + 1]:
            if 0 <= neighbor < len(path) and path[neighbor] == 0:
                tentative_g = g_score[current] + 1
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + abs(goal - neighbor)
                    if neighbor not in open_set:
                        open_set.append(neighbor)

    return None
