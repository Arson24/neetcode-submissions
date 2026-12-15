class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        found=0
        for i in matrix:
            for j in i:
                if j==target:
                    found=1
                    return True
        if found==0:
            return False