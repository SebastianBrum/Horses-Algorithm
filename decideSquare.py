from chessboard import Board

class Decision:
    def __init__(self):
        self.board = Board()
        self.usedColumns = [0] * 8
        self.row = -1

    def getSquare(self):
        self.row = self.chooseRow(self.row)
        column = self.chooseColumn(self.row)

        self.usedColumns[column] = 1

        print(self.row, column)

    def chooseRow(self, row) -> int:
        return row + 1

    def chooseColumn(self, row) -> int:
        safe = False
        column = 0

        while safe == False and column < 8:
            safeColumn = self.checkIfColumnIsEmpty(column)
            safeSquare = self.checkIfSquareIsAttacked(row, column)

            safe = safeColumn and safeSquare
            column += 1
        return column - 1

    # Checks if there is already a knight in the current column
    def checkIfColumnIsEmpty(self, column) -> bool:
        return self.usedColumns[column] == 0

    # Check if there is a knight in one of the squares that can attack the current square
    # It only checks upwards.
    def checkIfSquareIsAttacked(self, row, column) -> bool:
        # Array to store the column indexes that are 1 away from the current column
        firstColumn = [column - 1, column + 1]

        # Array to store the column indexes that are 2 away from the current column
        secondColumn = [column - 2, column + 2]

        # Array to store the two rows above the current row
        rows = [row - 2, row - 1]

        # Check if there is a knight on the squares one column away
        for columnBeingChecked in firstColumn:

            # Break out of the loop if the rows upwards are out of bounds
            if rows[0] < 0:
                break

            # Continue to the next iteration if the column being checked is out of bounds
            if columnBeingChecked < 0 or columnBeingChecked > 7:
                continue

            # Return true if there is a knight on the square being checked
            if self.board.chessboard[rows[0]][columnBeingChecked] == 1:
                return True

        # Check if there is a knight on the squares two columns away
        for columnBeingChecked in secondColumn:
            # Continue to the next iteration if the column bein checked is out of bounds
            if columnBeingChecked < 0 or columnBeingChecked > 7:
                continue

            # Break out of the loop if the rows upwards are out of bounds
            if rows[1] < 0:
                break

            #Return true if there is a knight in the square being checked
            if self.board.chessboard[rows[1]][columnBeingChecked] == 1:
                return True

        # Return False at the end if there was no knight in the squares being checked
        return True


test = Decision()
for i in range(8):
    test.getSquare()