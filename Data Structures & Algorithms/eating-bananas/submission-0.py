class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, sum(piles)
        while l <= r:
            m = l + (r-l)//2
            e = 0
            for b in piles:
                e += math.ceil(b / m)
            if e > h:
                l = m + 1
            else:
                r = m - 1
        return l
        