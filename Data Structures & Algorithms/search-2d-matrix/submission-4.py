class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #l, r = (0,0), (len(matrix)-1,len(matrix[0])-1)

        t, b = 0, len(matrix)-1
        row = -1

        while t <= b:
            print(t,b)
            r = matrix[(t+b)//2]
            print(r)
            if r[0] <= target <= r[len(matrix[0])-1]:
                row = r
                break
            elif r[0] > target:
                b = (t+b)//2 - 1
            else:
                t = (t+b)//2 + 1

        print(row)

        if row == -1:
            return False
            
        l, r = 0, len(matrix[0])
        while l <= r:
            m = (l+r)//2
            if row[m] == target:
                return True
            elif row[m] > target:
                r = m-1
            else:
                l = m+1

        

        return False