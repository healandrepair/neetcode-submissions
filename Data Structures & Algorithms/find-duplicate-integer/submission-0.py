class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        numsSet = set()

        for i in nums:
            if (i in numsSet):
                return i
            else:

                numsSet.add(i)

        
        