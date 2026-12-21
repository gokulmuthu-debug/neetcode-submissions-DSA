class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        lo, hi = 0, m-1
        while lo<=hi:
            k=(lo+hi)//2
            if target<matrix[k][0]: hi=k-1
            elif target>matrix[k][n-1]: lo=k+1
            else:
                l, r = 0, n-1
                while l<=r:
                    mid=(l+r)//2
                    if matrix[k][mid]>target: r=mid-1
                    elif matrix[k][mid]<target: l=mid+1
                    else: return True
                return False
        return False