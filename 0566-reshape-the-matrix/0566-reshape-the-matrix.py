class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        rows=len(mat)
        cols=len(mat[0])
        if rows*cols!=r*c:
            return mat
        else:
            arr=[]
            for i in range(rows):
                for j in range(cols):
                    arr.append(mat[i][j])
            res=[]
            k=0
            for i in range(r):
                row=[]
                for j in range(c):
                    row.append(arr[k])
                    k+=1
                res.append(row)
            return res
                    
            





        