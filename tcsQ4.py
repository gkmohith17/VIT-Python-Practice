def find_band_paths(grid, band_num):
    """Find continuous path for a given band number"""
    S = len(grid)
    visited = set()
    paths = []
    
    def get_neighbors(x, y):
        """Get valid neighboring cells that have the same band number"""
        neighbors = []
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:  # right, down, left, up
            nx, ny = x + dx, y + dy
            if (0 <= nx < S and 0 <= ny < S and 
                grid[nx][ny] == str(band_num) and 
                (nx, ny) not in visited):
                neighbors.append((nx, ny))
        return neighbors
    
    def is_valid_path(path):
        """Check if path follows band rules (no adjacent parallel segments)"""
        for i in range(1, len(path)-1):
            x1, y1 = path[i-1]
            x2, y2 = path[i]
            x3, y3 = path[i+1]
            # Check if movement is straight
            if (x1 == x2 == x3) or (y1 == y2 == y3):
                return False
        return True
    
    def dfs(x, y, current_path):
        """DFS to find continuous path"""
        visited.add((x, y))
        current_path.append((x, y))
        
        neighbors = get_neighbors(x, y)
        if not neighbors:
            if len(current_path) > 1 and is_valid_path(current_path):
                paths.append(current_path.copy())
        else:
            for nx, ny in neighbors:
                dfs(nx, ny, current_path)
        
        current_path.pop()
        visited.remove((x, y))
    
    # Find starting points for the band
    for i in range(S):
        for j in range(S):
            if grid[i][j] == str(band_num) and (i, j) not in visited:
                dfs(i, j, [])
    
    # Return the longest valid path (the complete band)
    return max(paths, key=len) if paths else []

def count_overlaps(path1, path2):
    """Count number of proper overlaps between two band paths"""
    overlaps = 0
    segments1 = list(zip(path1[:-1], path1[1:]))
    segments2 = list(zip(path2[:-1], path2[1:]))
    
    for (start1, end1) in segments1:
        for (start2, end2) in segments2:
            # Check if segments are perpendicular
            if ((start1[0] == end1[0] and start2[1] == end2[1]) or 
                (start1[1] == end1[1] and start2[0] == end2[0])):
                # Find intersection point
                if start1[0] == end1[0]:  # First segment is horizontal
                    x = start1[0]
                    y = start2[1]
                else:  # First segment is vertical
                    x = start2[0]
                    y = start1[1]
                
                # Check if intersection point is within both segments
                if (min(start1[0], end1[0]) <= x <= max(start1[0], end1[0]) and
                    min(start1[1], end1[1]) <= y <= max(start1[1], end1[1]) and
                    min(start2[0], end2[0]) <= x <= max(start2[0], end2[0]) and
                    min(start2[1], end2[1]) <= y <= max(start2[1], end2[1])):
                    overlaps += 1
    
    return overlaps

def check_interlocking(path1, path2):
    """Check if bands are interlocked"""
    S = max(max(x for x, _ in path1), max(y for _, y in path1)) + 1
    grid = [[0] * S for _ in range(S)]
    
    # Mark paths in grid
    for x, y in path1:
        grid[x][y] = 1
    for x, y in path2:
        if grid[x][y] == 1:
            grid[x][y] = 3  # Mark overlaps
        else:
            grid[x][y] = 2
            
    # For each overlap point, check if bands are interlocked
    for i in range(S):
        for j in range(S):
            if grid[i][j] == 3:
                # Get directions of both bands at overlap
                dir1_h = any((i, j-1) in zip(path1[:-1], path1[1:])) or any((i, j+1) in zip(path1[:-1], path1[1:]))
                dir2_h = any((i, j-1) in zip(path2[:-1], path2[1:])) or any((i, j+1) in zip(path2[:-1], path2[1:]))
                
                # If both bands are going in same direction at overlap, they're interlocked
                if dir1_h == dir2_h:
                    return True
    
    return False

def solve_bands(S, grid):
    """Main function to solve the bands problem"""
    # Find complete paths for both bands
    path1 = find_band_paths(grid, 1)
    path2 = find_band_paths(grid, 2)
    
    if not path1 or not path2:
        return "Impossible"
    
    # Check if bands are interlocked
    if check_interlocking(path1, path2):
        return "Impossible"
    
    # Count overlaps
    return count_overlaps(path1, path2)

def main():
    # Read input
    S = int(input())
    grid = [input() for _ in range(S)]
    
    # Solve and print result
    result = solve_bands(S, grid)
    print(result)

if __name__ == "__main__":
    main()