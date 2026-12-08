class Solution:
    def binarySearch(self, array, target):
        
        l = 0
        r = len(array) - 1
        m = None

        while l <= r:
            m = (l+r) // 2
            if (array[m] == target):
                return m

            if (array[m] < target):
                l = m + 1
            else:
                r = m - 1

        return -1

    def modifiedBinarySearch(self, array, target):
        l = 0 
        r = len(array) - 1
        m = -1
        while l <= r:
            m = (l+r) // 2
            print(m)

            if (array[m] == target):
                return m
            
            if (array[m] > target):
                r = m-1
            else:
                l = m+1 

        return r



    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # The plan here is to identify 1. the vertical rows first to find
        # the correct row to look into to find the array that has the 
        # bounds of the value. Do binary search once and then again.

        findRowList = []

        for row in matrix:
            findRowList.append(row[0])

        print(findRowList)
        findRow = self.modifiedBinarySearch(findRowList, target)

        print(findRow)
        findValue = self.binarySearch(matrix[findRow], target)
        return findValue != -1

    

        

    
