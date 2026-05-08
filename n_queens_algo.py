def dfs_n_queens(n):
    if n < 1:
        return []

    solutions = []
    
    def backtrack(row, placement):
        if row == n:
            solutions.append(placement[:])
            return
        
        for col in range(n):
            if is_safe(row, col, placement):
                placement.append(col)
                backtrack(row + 1, placement)
                placement.pop()
    
    backtrack(0, [])
    return solutions


def is_safe(row, col, placement):
    for r, c in enumerate(placement):
        if c == col or abs(r - row) == abs(c - col):
            return False
    return True