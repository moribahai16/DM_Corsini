class GridRunner:
    def __init__(self, lig: int):
        self.dim = lig
        self.reset()
    
    def reset(self):
        self.visited = {}
        self.orient = {}
    
    def target(self, start: tuple, end: tuple) -> list:
        x1, y1 = start
        x2, y2 = end
        dx = x2 - x1
        dy = y2 - y1
        steps = max(abs(dx), abs(dy)) or 1
        points = []
        
        for i in range(steps + 1):
            x = round(x1 + i * dx / steps)
            y = round(y1 + i * dy / steps)
            if 0 <= x < self.dim and 0 <= y < self.dim:
                points.append((x, y))
        return points
    
    def visit(self, coord: tuple, moves: list):
        x, y = coord
        self.visited[coord] = self.visited.get(coord, 0) + 1
        
        if coord not in self.orient:
            self.orient[coord] = {}
        
        for dx, dy in moves:
            move = (dx, dy)
            end = (x + dx, y + dy)
            path = self.target(coord, end)
            
            if move not in self.orient[coord]:
                self.orient[coord][move] = {
                    'path': path,
                    'length': len(path)
                }
            
            for point in path[1:]:
                self.visited[point] = self.visited.get(point, 0) + 1
    
    def all_paths(self):
        self.reset()
        n = self.dim
        
        # Points de départ et leurs directions
        start_points = {
            (0, 0): [(1, 0), (0, 1), (1, 1)],
            (0, n-1): [(0, -1), (1, -1)],
            (n-1, 0): [(-1, 0), (-1, 1)],
            (n-1, n-1): [(-1, -1), (0, -1)]
        }
        
        # Ajoute les bords
        for x in range(1, n-1):
            start_points[(x, 0)] = [(0, 1), (-1, 1), (1, 1)]
            start_points[(x, n-1)] = [(0, -1), (-1, -1), (1, -1)]
        
        for y in range(1, n-1):
            start_points[(0, y)] = [(1, 0), (1, -1), (1, 1)]
            start_points[(n-1, y)] = [(-1, 0), (-1, -1), (-1, 1)]
        
        for coord, moves in start_points.items():
            self.visit(coord, moves)
    
    def verify(self) -> bool:
        n = self.dim
        total_cells = n * n
        
        # Vérifie que toutes les cellules sont visitées
        if len(self.visited) != total_cells:
            return False
        
        # Vérifie le nombre de visites pour chaque cellule
        for (x, y), count in self.visited.items():
            if (x, y) in [(0, 0), (0, n-1), (n-1, 0), (n-1, n-1)]:  # Coins
                if count != 3:
                    return False
            elif x == 0 or x == n-1 or y == 0 or y == n-1:  # Bords
                if count != 4:
                    return False
            else:  # Centre
                if count != 8:
                    return False
        
        # Vérifie le nombre d'orientations
        expected_orient = 4 * (n - 2) + 4  # 4 coins + 4*(n-2) bords
        if len(self.orient) != expected_orient:
            return False
            
        return True

    
if __name__ == "__main__":
    g=GridRunner(7)
    print(g.target((0,0), (1,1) ))
    print(g.visit((0,0), [(1,1),(0,1)]))
    print(g.visited)