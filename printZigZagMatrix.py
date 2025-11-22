# Question: Given a matrix of 2D array of n rows and m columns. Print this matrix in ZIG-ZAG fashion as shown in figure. 

class Solution:
    def printZigZag(grid: [[]]) -> list:
        ROWS, COLS = len(grid), len(grid[0])
        r,c = 0, 0

        # indicates direction of the diagonal
        switchDirection = True
        
        # start with 0,0 index
        res = [grid[r][c]]

        while r+1 < ROWS or c+1 < COLS:
            '''
              checks which direction to move right or bottom before moving diagonal:
              - If the dierction is to move from top right to bottom left:
                - ideal pivot is to move right, check if right tile exists and move
                - if right tile does not exist move to the bottom tile
              - If the dierction is to move from bottom left to top right:
                - ideal pivot is to move bottom, check if bottom tile exists and move
                - if bottom tile does not exist move to the right tile
            '''
            if (switchDirection and c+1 < COLS) or (not switchDirection and r+1 >= ROWS):
                c+=1
            else:
                r+=1
            res.append(grid[r][c])

            # logic to move diagonally and check if there is a path
            while ( switchDirection and c-1>=0 and r+1<ROWS) or (not switchDirection and c+1<COLS and r-1>=0):
                if switchDirection: 
                    # move from top right to bottom left
                    c-=1
                    r+=1
                else:
                    # move from bottom left to top right
                    c+=1
                    r-=1
                res.append(grid[r][c])
            switchDirection = not switchDirection
        return res

grid = [[1, 2, 3], 
        [4, 5, 6],
        [7, 8, 9]]
print(Solution.printZigZag(grid))
