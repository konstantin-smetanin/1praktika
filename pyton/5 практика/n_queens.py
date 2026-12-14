def n_queens(n):
    def place(row, cols, diag_sum, diag_diff):
        if row == n:
            return 1
        count = 0
        for col in range(n):
            if col in cols:
                continue
            s = row + col
            d = row - col
            if s in diag_sum or d in diag_diff:
                continue
            cols.add(col)
            diag_sum.add(s)
            diag_diff.add(d)
            count += place(row + 1, cols, diag_sum, diag_diff)
            cols.remove(col)
            diag_sum.remove(s)
            diag_diff.remove(d)
        return count
    return place(0, set(), set(), set())
if __name__ == "__main__":
    print(n_queens(1))
    print(n_queens(2))
    print(n_queens(3))
    print(n_queens(4))
    print(n_queens(8))
