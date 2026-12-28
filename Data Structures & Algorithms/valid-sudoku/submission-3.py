class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        
        for seq in range(0, 9):

            row = seq
            uniqNum = [0]*10
            for col in range(0,9):
                if board[row][col] == '.':
                    continue
                val = ord(board[row][col]) - ord('0')

                if uniqNum[val] != 0:
                    print(f"row validation fail {row}{col}")
                    return False #this row fails the validation

                uniqNum[val] = 1
            #column = seq
            col = seq
            uniqNum = [0]*10
            for row in range(0, 9):
                if board[row][col] == '.':
                    continue
                val = ord(board[row][col]) - ord('0')

                if uniqNum[val] != 0:
                    print(f"col validation fail {row}{col}")
                    return False #this col fails the validation

                uniqNum[val] = 1
            #box = seq + 1
            '''
            1 2 3
            4 5 6
            7 8 9



            how a 5th box will have 
                row is 5-1 to 8-1
                col is 5%3 + 1 to 5%3 + 4

                row range (box -1 : box + 3 -1)
                  col range (box%3 + 1 :box%3 +4) 
            '''
            
            box = seq + 1

            '''
            box 1, 2, 3 -> row from 0, 1, 2
            box 4, 5, 6 -> row from 2, 3, 4
            box 7, 8, 9 -> row from 5, 6, 7

            '''

            boxRanges = ((0, 1, 2), (3, 4, 5), (6, 7, 8))
            boxRange = boxRanges[int((box-1)/3)]

            uniqNum = [0]*10

            '''
            1st, 4th, 7th box has columns 0, 1, 2 -> %3 == 1
            2nd, 5th, 8th box has columns 3, 4, 5 -> %3 == 2
            3rd, 6th, 9th box has columns 6, 7, 8 -> %3 == 0
            '''

            colRanges = ((6, 7, 8), (0, 1, 2), (3, 4, 5))

            colRangeCurr = colRanges[box % 3]

            #print(f"\n\n\nnew box {box}")

            for row in boxRange:
                for col in colRangeCurr:

                    #print(f"{row} .. {col}")

                    if board[row][col] == '.':
                        continue

                    val = ord(board[row][col]) - ord('0')

                    if uniqNum[val] != 0:
                        #print(f"box validation fail {box} :: {row}{col} :: repeat {val}")
                        return False #this col fails the validation

                    uniqNum[val] = 1

        return True