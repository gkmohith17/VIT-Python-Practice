class Card:
    def __init__(self, x, y, z, plane):
        self.x = x
        self.y = y 
        self.z = z
        self.plane = plane
        self.vertices = self._calculate_vertices()
        
    def _calculate_vertices(self):
        vertices = set()
        if self.plane == 'xy':
            vertices.add((self.x, self.y, self.z))
            vertices.add((self.x + 1, self.y, self.z))
            vertices.add((self.x + 1, self.y + 1, self.z))
            vertices.add((self.x, self.y + 1, self.z))
        elif self.plane == 'yz':
            vertices.add((self.x, self.y, self.z))
            vertices.add((self.x, self.y + 1, self.z))
            vertices.add((self.x, self.y + 1, self.z + 1))
            vertices.add((self.x, self.y, self.z + 1))
        else:  # xz
            vertices.add((self.x, self.y, self.z))
            vertices.add((self.x + 1, self.y, self.z))
            vertices.add((self.x + 1, self.y, self.z + 1))
            vertices.add((self.x, self.y, self.z + 1))
        return vertices

def get_box_dimensions(cards):
    all_points = set()
    for card in cards:
        all_points.update(card.vertices)
    
    x_coords = [x for x, _, _ in all_points]
    y_coords = [y for _, y, _ in all_points]
    z_coords = [z for _, _, z in all_points]
    
    return (
        (min(x_coords), max(x_coords)),
        (min(y_coords), max(y_coords)),
        (min(z_coords), max(z_coords))
    )

def is_face_covered(point, direction, cards):
    """Check if there's a card covering the given point in the given direction."""
    x, y, z = point
    
    if direction == 'xy':
        return any(
            card.plane == 'xy' and 
            card.x <= x < card.x + 1 and 
            card.y <= y < card.y + 1 and 
            card.z == z
            for card in cards
        )
    elif direction == 'yz':
        return any(
            card.plane == 'yz' and 
            card.x == x and 
            card.y <= y < card.y + 1 and 
            card.z <= z < card.z + 1
            for card in cards
        )
    else:  # xz
        return any(
            card.plane == 'xz' and 
            card.x <= x < card.x + 1 and 
            card.y == y and 
            card.z <= z < card.z + 1
            for card in cards
        )

def find_missing_card(cards):
    # Get box dimensions
    (min_x, max_x), (min_y, max_y), (min_z, max_z) = get_box_dimensions(cards)
    
    # Check each unit cube in the box
    for x in range(min_x, max_x):
        for y in range(min_y, max_y):
            for z in range(min_z, max_z):
                # Check each face of the unit cube
                point = (x, y, z)
                
                # Check if any face is uncovered
                faces = [
                    ('xy', z), ('xy', z + 1),
                    ('yz', x), ('yz', x + 1),
                    ('xz', y), ('xz', y + 1)
                ]
                
                missing_faces = []
                for plane, coord in faces:
                    if not is_face_covered(point, plane, cards):
                        if plane == 'xy':
                            missing_faces.append((x, y, z))
                        elif plane == 'yz':
                            missing_faces.append((x, y, z))
                        else:  # xz
                            missing_faces.append((x, y, z))
                
                if len(missing_faces) == 4:  # We found a missing card
                    x, y, z = missing_faces[0]
                    # Determine which plane the missing card should be in
                    if all(is_face_covered((x, y, z), 'yz', cards) for z in range(min_z, max_z + 1)):
                        return f"{x} {y} {z} xy"
                    elif all(is_face_covered((x, y, z), 'xz', cards) for y in range(min_y, max_y + 1)):
                        return f"{x} {y} {z} yz"
                    else:
                        return f"{x} {y} {z} xz"
    
    return None

def calculate_volume(cards):
    (min_x, max_x), (min_y, max_y), (min_z, max_z) = get_box_dimensions(cards)
    return (max_x - min_x) * (max_y - min_y) * (max_z - min_z)

def solve_cardbox(N, card_inputs):
    # Parse input and create Card objects
    cards = []
    for i in range(N):
        x, y, z, plane = card_inputs[i].split()
        cards.append(Card(int(x), int(y), int(z), plane))
    
    # Try to find a missing card
    missing_card = find_missing_card(cards)
    
    # If there's no missing card, calculate volume
    if missing_card is None:
        return calculate_volume(cards)
    else:
        return missing_card

# Example usage
def main():
    N = int(input())
    card_inputs = []
    for _ in range(N):
        card_inputs.append(input())
    
    result = solve_cardbox(N, card_inputs)
    print(result)

if __name__ == "__main__":
    main()