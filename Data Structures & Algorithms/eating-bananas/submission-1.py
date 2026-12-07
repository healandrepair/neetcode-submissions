import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        lowestK = max(piles)
        while l <= r:
            m = (l + r) // 2

            hrs = 0
            for i in piles:
                hrs += math.ceil(i/m)

        
            if (hrs <= h):
                if (lowestK > m):
                    lowestK = m
                r = m - 1
            else:
                l = m + 1

        return lowestK

            

            # for i in range(l, r):
            #     tempK = max(tempK, math.upper(piles[i]/m))

        

            
        
