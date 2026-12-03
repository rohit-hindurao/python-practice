def create_waypoint(name: str , x:float , y:float , priority: int = 0) ->dict:
    return {"name": name , "x": x, "y":y,"priority": priority}

def compute_path_length(waypoints:list[dict]) -> float:
    if len(waypoints) < 2:
        return 0.0
    total = 0.0
    for i in range(len(waypoints)- 1):
        current = waypoints[i]
        next_wp = waypoints[i + 1]
        dx = next_wp["x"] - current["x"]
        dy = next_wp["y"] - current["y"]
        total += (dx**2 + dy**2)**0.5
    return round(total,2)

def format_waypoint(wp: dict)->str:
    return f"[P{wp['priority']}] {wp['name']} @ ({wp['x']}, {wp['y']})"


def sort_by_priority(waypoints: list[dict])->list[dict]:
    result = waypoints.copy()
    for i in range(len(result)):
        best = i
        for j in range (i + 1,len(result)):
            if result[j]['priority'] > result[best]['priority']:
                best = j
        result[i], result[best] = result[best], result[i]
    return result


if __name__ == "__main__":
    path = [
        create_waypoint("dock", 0.0, 0.0, 1),
        create_waypoint("shelf_A", 3.0, 4.0, 3),
        create_waypoint("pickup", 6.0, 4.0),
        create_waypoint("charger", 6.0, 8.0, 2),
    ]

    print("=== Original Path ===")
    for wp in path:
        print(" ", format_waypoint(wp))
    print("Total distance:", compute_path_length(path))

    print("\n=== Sorted by Priority ===")
    sorted_path = sort_by_priority(path)
    for wp in sorted_path:
        print(" ", format_waypoint(wp))
    print("Total distance:", compute_path_length(sorted_path))