class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        
        lowestVal = nums[0]
        while l <= r:
            m = (l + r) // 2
            lowestVal = min(nums[m], lowestVal)
            # 3 < 2
            # 6

            if (nums[m] >= nums[r]):
                l = m + 1
            else:
                r = m - 1


        return lowestVal
            
            



            