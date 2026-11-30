import heapq


class HospitalDeliveryAgent:

  def __init__(self, hospital_map):
    self.grid = hospital_map
    self.rows = len(hospital_map)
    self.cols = len(hospital_map[0])

  def heuristic(self, current, goal):
    # Manhattan distance heuristic for grid navigation
    return abs(current[0] - goal[0]) + abs(current[1] - goal[1])

  def get_neighbors(self, position):
    # Possible movements: Up, Down, Left, Right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []
    for dr, dc in directions:
      r, c = position[0] + dr, position[1] + dc
      # Check grid boundaries and ensure corridor is not blocked (0 = open, 1 = blocked)
      if 0 <= r < self.rows and 0 <= c < self.cols and self.grid[r][c] == 0:
        neighbors.append((r, c))
    return neighbors

  def plan_route(self, start, goal):
    """Uses A* Search to find the shortest path from start to goal."""
    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}
    g_score = {start: 0}
    f_score = {start: self.heuristic(start, goal)}

    while open_list:
      _, current = heapq.heappop(open_list)

      # Goal state reached
      if current == goal:
        return self.reconstruct_path(came_from, current)

      for neighbor in self.get_neighbors(current):
        tentative_g = g_score[current] + 1  # Each step has cost 1

        if neighbor not in g_score or tentative_g < g_score[neighbor]:
          came_from[neighbor] = current
          g_score[neighbor] = tentative_g
          f_score[neighbor] = tentative_g + self.heuristic(neighbor, goal)
          heapq.heappush(open_list, (f_score[neighbor], neighbor))

    return None  # No valid route found

  def reconstruct_path(self, came_from, current):
    path = [current]
    while current in came_from:
      current = came_from[current]
      path.append(current)
    path.reverse()
    return path

  def deliver_medicines(self, pharmacy_loc, departments):
    current_pos = pharmacy_loc
    print(f"Starting at Pharmacy: {current_pos}\n")

    for dept_name, dept_loc in departments.items():
      print(f"Planning route to {dept_name} {dept_loc}...")
      route = self.plan_route(current_pos, dept_loc)

      if route:
        print(f"  -> Shortest Route ({len(route)-1} steps): {route}")
        print(f"  -> Medicine delivered to {dept_name}!\n")
        current_pos = dept_loc  # Update agent's current state
      else:
        print(f"  -> ALERT: Route to {dept_name} is completely blocked!\n")


# --- Example Execution ---
if __name__ == "__main__":
  # 0 = Open Corridor, 1 = Blocked Corridor
  hospital_floor = [,
 ,
 ,
 ,
 ,
  ]

  pharmacy = (0, 0)
  delivery_targets = {
      "ICU": (2, 4),
      "Pediatrics": (4, 0),
      "Cardiology": (0, 4),
  }

  robot = HospitalDeliveryAgent(hospital_floor)
  robot.deliver_medicines(pharmacy, delivery_targets)
