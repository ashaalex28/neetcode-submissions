class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """isvalidRow"""
        for row in board:
            s=set()
            for i in range(9):
                if row[i] in s:
                    return False
                if row[i]!=".":
                    s.add(row[i])
        isValidRows=True
        """isvalidColumn"""
        
        for i in range(9):
            s=set()
            for j in range(9):
                if board[j][i] in s:
                    return False
                if board[j][i]!=".":
                    s.add(board[j][i])

        isValidColumns= True
        
        for k in range(0,9,3):
            for l in range(0,9,3):
                s=set()
            
                for i in range(k,k+3):
                
                    for j in range(l,l+3):
                        if board[i][j] in s:
                            return False
                        if board[i][j]!=".":
                            s.add(board[i][j])
                
                isValidSubBox=True

        if isValidRows and isValidColumns and isValidSubBox:
            return True
        return False
        