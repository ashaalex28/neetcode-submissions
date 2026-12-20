class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
      """find vmid..array whose first element <target .perform binary search on the result aaray"""
      start=0
      end=len(matrix)-1
      while start<=end:
        vmid=start+(end-start)//2
        if matrix[vmid][0]>target:
            end=vmid-1
        elif matrix[vmid][0]<target:
            if matrix[vmid][-1]<target:
                start=vmid+1
            else:
                #perform binary search on matrix[vmid]
                l=0
                r=len(matrix[vmid])-1
                while l<=r:
                    hmid=l+(r-l)//2
                    if matrix[vmid][hmid]==target:
                        return True
                    elif matrix[vmid][hmid]<target:
                        l=hmid+1
                    else:
                        r=hmid-1
                return False
        else:
            return True
      return False