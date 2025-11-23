def solve_dance_rev(instructions):
    """
    Solve the Dance Revolution problem to find minimum leg movements needed.
    
    Args:
        instructions: List of strings representing required tile positions
                     (each can be 'up', 'down', 'left', or 'right')
    Returns:
        Integer representing minimum number of leg movements required
    """
    def can_reach_without_move(pos1, pos2, target):
        """Check if target position can be reached using current foot positions"""
        return target == pos1 or target == pos2
    
    # Initialize dp array
    # dp[i][pos1][pos2] represents min moves needed up to instruction i
    # with feet at positions pos1 and pos2
    positions = ['up', 'down', 'left', 'right']
    pos_to_idx = {pos: idx for idx, pos in enumerate(positions)}
    n = len(instructions)
    INF = float('inf')
    
    # dp[instruction_idx][left_foot_pos][right_foot_pos]
    dp = [[[INF] * 4 for _ in range(4)] for _ in range(n)]
    
    # Initialize first instruction - we can start from any position
    target_idx = pos_to_idx[instructions[0]]
    for left in range(4):
        for right in range(4):
            if left != right:  # Feet can't be on same tile
                if can_reach_without_move(positions[left], positions[right], instructions[0]):
                    dp[0][left][right] = 0
                else:
                    dp[0][left][right] = 1

    # Fill dp array for remaining instructions
    for i in range(1, n):
        target = instructions[i]
        target_idx = pos_to_idx[target]
        
        for left in range(4):
            for right in range(4):
                if left == right:  # Skip invalid positions
                    continue
                    
                # For each previous position combination
                for prev_left in range(4):
                    for prev_right in range(4):
                        if prev_left == prev_right:
                            continue
                            
                        # Skip if previous state was unreachable
                        if dp[i-1][prev_left][prev_right] == INF:
                            continue
                        
                        # Check if current position pair can be reached from previous pair
                        # and if it satisfies current instruction
                        if (left == prev_left and right == prev_right):
                            # Same position as before
                            if can_reach_without_move(positions[left], positions[right], target):
                                dp[i][left][right] = min(
                                    dp[i][left][right],
                                    dp[i-1][prev_left][prev_right]
                                )
                        elif (left == prev_left and right != prev_right) or \
                             (left != prev_left and right == prev_right):
                            # Only one foot moved
                            if can_reach_without_move(positions[left], positions[right], target):
                                dp[i][left][right] = min(
                                    dp[i][left][right],
                                    dp[i-1][prev_left][prev_right] + 1
                                )
    
    # Find minimum moves among all possible final positions
    min_moves = INF
    for left in range(4):
        for right in range(4):
            if left != right:
                min_moves = min(min_moves, dp[n-1][left][right])
    
    return min_moves

# Process input and run solver
def main():
    n = int(input())
    instructions = [input().strip() for _ in range(n)]
    result = solve_dance_rev(instructions)
    print(result)

if __name__ == "__main__":
    main()