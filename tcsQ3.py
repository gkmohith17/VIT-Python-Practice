# Define the correct 7-segment patterns for digits and operators
def get_correct_patterns():
    """Returns dictionary of correct patterns for all digits and operators"""
    return {
        '0': [" * ", "| |", "|_|"],
        '1': ["   ", "  |", "  |"],
        '2': [" * ", " _|", "|_ "],
        '3': [" * ", " _|", " _|"],
        '4': ["   ", "|_|", "  |"],
        '5': [" * ", "|_ ", " _|"],
        '6': [" * ", "|_ ", "|_|"],
        '7': [" * ", "  |", "  |"],
        '8': [" * ", "|_|", "|_|"],
        '9': [" * ", "|_|", " _|"],
        '+': ["   ", " * ", " | "],
        '-': ["   ", " * ", "   "],
        '*': ["   ", "***", "   "],
        '%': ["   ", "/  ", "  /"],
        '=': ["   ", "= =", "   "]
    }

def extract_characters(display):
    """
    Extract individual 3x3 characters from the display
    Returns list of characters where each character is a 3x3 matrix
    """
    chars = []
    for i in range(0, len(display[0]), 3):
        char = [row[i:i+3] for row in display]
        chars.append(char)
    return chars

def compare_patterns(pattern1, pattern2):
    """
    Compare two patterns and return number of differences
    and positions where they differ
    """
    differences = []
    for i in range(3):
        for j in range(3):
            if pattern1[i][j] != pattern2[i][j]:
                differences.append((i, j))
    return len(differences), differences

def identify_character(pattern, patterns):
    """
    Identify which character a pattern most closely matches
    Returns list of possible matches with 0 or 1 difference
    """
    matches = []
    for char, correct_pattern in patterns.items():
        diff_count, diff_positions = compare_patterns(pattern, correct_pattern)
        if diff_count <= 1:  # Allow for one faulty segment
            matches.append((char, diff_count, diff_positions))
    return matches

def evaluate_expression(expr):
    """Evaluate expression from left to right"""
    try:
        nums = []
        ops = []
        curr_num = ""
        
        for char in expr:
            if char.isdigit():
                curr_num += char
            elif char in "+-*%":
                if curr_num:
                    nums.append(int(curr_num))
                    curr_num = ""
                ops.append(char)
        
        if curr_num:
            nums.append(int(curr_num))
        
        result = nums[0]
        for i, op in enumerate(ops):
            if op == '+':
                result += nums[i + 1]
            elif op == '-':
                result -= nums[i + 1]
            elif op == '*':
                result *= nums[i + 1]
            elif op == '%':
                result %= nums[i + 1]
                
        return result
    except:
        return None

def solve_faulty_segment(N, display):
    """
    Find the position of the faulty segment
    
    Args:
        N: Length of equation
        display: List of 3 strings representing the display
    
    Returns:
        Position of faulty character (1-based indexing)
    """
    patterns = get_correct_patterns()
    chars = extract_characters(display)
    
    # Split equation into left and right sides
    equation = ""
    rhs = ""
    equal_found = False
    
    # Process each character
    for i, char in enumerate(chars):
        possible_chars = identify_character(char, patterns)
        
        # If equal sign is found, start building RHS
        if any(match[0] == '=' for match in possible_chars):
            equal_found = True
            equation += '='
            continue
            
        if equal_found:
            rhs += possible_chars[0][0]  # RHS is guaranteed to be correct
        else:
            equation += possible_chars[0][0]
    
    # Try all possible corrections
    for pos in range(len(chars)):
        if pos >= len(equation):  # Skip RHS
            continue
            
        orig_char = equation[pos]
        char_pattern = chars[pos]
        possible_chars = identify_character(char_pattern, patterns)
        
        for new_char, diff_count, _ in possible_chars:
            if diff_count == 1 and new_char != orig_char:  # Found a possible correction
                test_equation = equation[:pos] + new_char + equation[pos+1:]
                lhs = test_equation.split('=')[0]
                
                # Evaluate and check if equation becomes valid
                result = evaluate_expression(lhs)
                if result is not None and str(result) == rhs:
                    return pos + 1  # Convert to 1-based indexing
    
    return None  # No solution found

def main():
    # Read input
    N = int(input())
    display = [input() for _ in range(3)]
    
    # Solve and output result
    result = solve_faulty_segment(N, display)
    print(result)

if __name__ == "__main__":
    main()