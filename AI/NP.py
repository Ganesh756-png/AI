
grid = [
    [2, 4, 6, 8],
    [3, 6, 9, None], 
    [5, 10, 15, 20]
]


def find_missing(grid):
   
    for row_index, row in enumerate(grid):
        print(f"Row {row_index + 1}: ", end="")
        for col_index, val in enumerate(row):
            if val is None:
                
                if col_index >= 2:
                    diff = row[col_index - 1] - row[col_index - 2]
                    row[col_index] = row[col_index - 1] + diff
                else:
                    row[col_index] = "Cannot determine"
            print(f"{row[col_index]}", end="  ")
        print()


find_missing(grid)
