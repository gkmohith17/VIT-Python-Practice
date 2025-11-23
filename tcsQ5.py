def is_point_on_line(x, y, x1, y1, x2, y2):
    """Check if point (x,y) lies on line segment from (x1,y1) to (x2,y2)"""
    # Check if point lies on bounding box of line segment
    if not (min(x1, x2) <= x <= max(x1, x2) and 
            min(y1, y2) <= y <= max(y1, y2)):
        return False
    
    # For vertical line
    if x1 == x2:
        return x == x1
    
    # For horizontal line
    if y1 == y2:
        return y == y1
    
    # For diagonal line
    # Check if point lies on line using slope
    return abs((y2-y1)*(x-x1) - (x2-x1)*(y-y1)) < 1e-10

def find_intersection(line1, line2):
    """Find intersection point of two lines if exists"""
    x1, y1, x2, y2 = line1
    x3, y3, x4, y4 = line2
    
    # Handle parallel or coincident lines
    if (x2-x1)*(y4-y3) == (x4-x3)*(y2-y1):
        return None
    
    # Calculate intersection point
    px = ((x1*y2 - y1*x2)*(x3 - x4) - (x1 - x2)*(x3*y4 - y3*x4)) / \
         ((x1 - x2)*(y3 - y4) - (y1 - y2)*(x3 - x4))
    py = ((x1*y2 - y1*x2)*(y3 - y4) - (y1 - y2)*(x3*y4 - y3*x4)) / \
         ((x1 - x2)*(y3 - y4) - (y1 - y2)*(x3 - x4))
    
    # Check if intersection point lies on both line segments
    if is_point_on_line(px, py, x1, y1, x2, y2) and \
       is_point_on_line(px, py, x3, y3, x4, y4):
        return (round(px), round(py))
    
    return None

def count_cells_on_line(x1, y1, x2, y2, intersection):
    """Count cells a line touches from intersection point to endpoint"""
    ix, iy = intersection
    
    # Count cells for each endpoint
    cells1 = cells_between_points(ix, iy, x1, y1)
    cells2 = cells_between_points(ix, iy, x2, y2)
    
    return cells1, cells2

def cells_between_points(x1, y1, x2, y2):
    """Count number of cells between two points"""
    # For vertical line
    if x1 == x2:
        return abs(y2 - y1)
    
    # For horizontal line
    if y1 == y2:
        return abs(x2 - x1)
    
    # For diagonal line
    return abs(x2 - x1)  # Since we're guaranteed diagonal lines are 45 degrees

def calculate_star_intensity(lines, intersection):
    """Calculate intensity of star at given intersection point"""
    cell_counts = []
    
    for line in lines:
        # Get cell counts from intersection to both endpoints
        counts = count_cells_on_line(*line, intersection)
        cell_counts.extend(counts)
    
    return min(cell_counts)

def solve_magic_stars(N, lines, K):
    """
    Calculate total intensity of K-stars
    
    Args:
        N: Number of lines
        lines: List of lines [(x1,y1,x2,y2),...]
        K: Type of star to find (number of intersecting lines)
    
    Returns:
        Total intensity of all K-stars
    """
    # Find all intersections
    intersections = {}  # Dictionary: intersection point -> list of lines
    
    for i in range(N):
        for j in range(i+1, N):
            intersection = find_intersection(lines[i], lines[j])
            if intersection:
                if intersection not in intersections:
                    intersections[intersection] = []
                intersections[intersection].append(lines[i])
                intersections[intersection].append(lines[j])
    
    # Find K-stars and calculate their intensities
    total_intensity = 0
    for point, point_lines in intersections.items():
        # Remove duplicate lines
        unique_lines = list(set(tuple(line) for line in point_lines))
        
        # Check if this is a K-star
        if len(unique_lines) == K:
            intensity = calculate_star_intensity(unique_lines, point)
            total_intensity += intensity
    
    return total_intensity

def main():
    # Read input
    N = int(input())
    lines = []
    for _ in range(N):
        x1, y1, x2, y2 = map(int, input().split())
        lines.append((x1, y1, x2, y2))
    K = int(input())
    
    # Solve and print result
    result = solve_magic_stars(N, lines, K)
    print(result)

if __name__ == "__main__":
    main()