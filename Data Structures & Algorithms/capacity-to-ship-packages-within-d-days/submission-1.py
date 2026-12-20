class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        ans = 0
        while l <= r:
            m = l + (r - l) // 2
            d = 0
            c = 0
            for w in weights:
                if c + w > m:
                    d += 1
                    c = w
                else:
                    c += w
            d += 1
            if d == days:
                ans = min(ans, d)
                r = m - 1
            elif d > days:
                l = m + 1
            else:
                r = m - 1
        return l