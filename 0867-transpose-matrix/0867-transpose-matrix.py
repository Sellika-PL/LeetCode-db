class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        row=len(matrix)
        col=len(matrix[0])
        arr=[]
        for i in range(col):
            rows=[]
            for j in range(row):
                rows.append(matrix[j][i])

            arr.append(rows)
        return arr
            




        