def max_words_arrangement(words, N, M):
    """
    Find maximum number of words that can be arranged in N lines of length M.
    
    Args:
        words: List of strings containing the words
        N: Number of lines available
        M: Maximum length of each line
        
    Returns:
        Integer representing maximum number of words that can be arranged
    """
    def can_fit_words_on_line(subset, line_length):
        """Check if given subset of words can fit on a line with spaces between them"""
        # Calculate total length including single spaces between words
        total_length = sum(len(word) for word in subset)
        spaces_needed = len(subset) - 1  # One space between each word
        return total_length + spaces_needed <= line_length

    def find_valid_line_combinations(words, line_length):
        """Find all valid combinations of words that can fit on a single line"""
        valid_combinations = []
        n = len(words)
        
        # Try all possible combinations of words
        for mask in range(1 << n):  # Using bit manipulation for combinations
            current_combination = []
            for i in range(n):
                if mask & (1 << i):
                    current_combination.append(words[i])
            
            # Check if this combination can fit on one line
            if can_fit_words_on_line(current_combination, line_length):
                valid_combinations.append(set(current_combination))
                
        return valid_combinations

    def solve_arrangement(remaining_words, lines_left, memo):
        """
        Recursive function to find maximum words that can be arranged
        using dynamic programming with memoization
        """
        # Convert remaining words to tuple for hashing
        state = (tuple(sorted(remaining_words)), lines_left)
        
        # Return memoized result if available
        if state in memo:
            return memo[state]
        
        # Base cases
        if lines_left == 0:
            return 0
        if not remaining_words:
            return 0
        
        # Convert to list for easy manipulation
        remaining_words = list(remaining_words)
        
        # Find all valid combinations for current line
        valid_combinations = find_valid_line_combinations(remaining_words, M)
        
        max_words = 0
        # Try each valid combination for current line
        for combination in valid_combinations:
            # Recursively solve for remaining words and lines
            new_remaining = set(word for word in remaining_words if word not in combination)
            words_used = len(combination) + solve_arrangement(new_remaining, lines_left - 1, memo)
            max_words = max(max_words, words_used)
        
        # Memoize result
        memo[state] = max_words
        return max_words

    # Convert words list to set for efficient operations
    words_set = set(words)
    
    # Remove words that are too long for a single line
    valid_words = set(word for word in words_set if len(word) <= M)
    
    # Initialize memoization dictionary
    memo = {}
    
    # Get result
    return solve_arrangement(valid_words, N, memo)

# Process input and run solver
def main():
    # Read input
    K = int(input())
    words = [input().strip() for _ in range(K)]
    N, M = map(int, input().split())
    
    # Solve and output result
    result = max_words_arrangement(words, N, M)
    print(result)

if __name__ == "__main__":
    main()