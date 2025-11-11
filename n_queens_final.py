def print_board(board):
    for row in board:
        for val in row:
            if(val == 1):
                print("Q",end=" ")
            else:
                print("_",end = " ")
        print()
        
def is_safe(board,row,col):
    n = len(board)
    for i in range(row):
        if(board[i][col]==1):
            return False
    
    i,j= row-1,col-1
    while(i>=0 and j>=0):
        if(board[i][j] == 1):
            return False
        i -= 1
        j -= 1
    
    i,j =row-1,col+1
    while(i>=0 and j<n):
        if(board[i][j] == 1):
            return False
        i -= 1
        j += 1

    return True

def solve_nqueen(board,row):
    n = len(board)
    if(row>=n):
        return True
    
    for col in range(n):
        if(is_safe(board,row,col)):
            board[row][col] = 1

            if(solve_nqueen(board,row+1)):
                return True
        
            board[row][col] = 0
    return False

n = int(input("Enter number of queens: "))
first_col = int(input("Enter col of the first queen: "))
board = []
for i in range(n):
    row = []
    for j in range(n):
        row.append(0)
    board.append(row)

board[0][first_col-1] = 1

print("Board set")
print_board(board)

if(solve_nqueen(board,1)):
    print("Solved sucessfully")
    print_board(board)
else:
    print("No solution exists")






        



        
    

