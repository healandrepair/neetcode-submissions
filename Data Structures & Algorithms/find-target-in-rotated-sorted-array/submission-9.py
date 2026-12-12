class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

    
        while l <= r:
            # the idea here is that the m point can either be in l or r's sorted array
            m = (l + r )// 2

            print(nums[m])
            if (nums[m] == target):
                return m

            if (nums[l] <= nums[m]):
                if (nums[l] <= target <= nums[m]):
                    r = m - 1
                else:
                    l = m + 1
            else:
                if (nums[m] <= target <= nums[r]):
                    l = m + 1
                else:
                    r = m - 1
    

        return -1
