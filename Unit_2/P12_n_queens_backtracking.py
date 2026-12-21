def solve_n_queens(n):
    solutions=[]
    def safe(cols,row,col):
        return all(col!=c and abs(col-c)!=row-r for r,c in enumerate(cols))
    def backtrack(cols):
        row=len(cols)
        if row==n: solutions.append(cols[:]); return
        for col in range(n):
            if safe(cols,row,col): backtrack(cols+[col])
    backtrack([])
    return solutions
if __name__=="__main__":
    sols=solve_n_queens(8); print("Number of solutions:",len(sols))
    for row,col in enumerate(sols[0]): print("."*col+"Q"+"."*(7-col))
