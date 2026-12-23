class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        m, n = len(mat), len(mat[0])
        if m * n != r * c:
            return mat
        
        reshaped = [[0] * c for _ in range(r)]
        count = 0
        
        for i in range(m):
            for j in range(n):
                reshaped[count // c][count % c] = mat[i][j]
                count += 1
        
        return reshaped
        '''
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
            return res'''
                    
            





        