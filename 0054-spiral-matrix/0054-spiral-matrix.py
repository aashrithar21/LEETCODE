class Solution(object):
    def spiralOrder(self, matrix):
        res = []
        while matrix:
            res += matrix.pop(0) if matrix else []
            if matrix and matrix[0] :
                for i in matrix:
                    #if i < len(matrix):
                    res += [i.pop()] 
                    #if matrix [i] == []: matrix.pop(i)
            res += matrix.pop()[::-1] if matrix else []
            if matrix and matrix[0] :
                for i in matrix[::-1]:
                    #if i < len(matrix):
                    res += [i.pop(0)]
                #if matrix[i] == [] : matrix.pop(i)
        return res
       
        