class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        '''
        u: have to find minimum eating rate,
            max of the pile is the upper bound for eating rate
            
            eating rate for each pile is piles[i] / k
        p: 

        '''
        l = 1
        r = max(piles)
        ans = r

        while l <= r:
            k = (l + r) // 2
            hours = 0 

            # calculate how many hours that eating all piles takes
            for p in piles:
                hours += math.ceil(p/k)

            # if it took less time than necessary, we can try for a smaller k
            if hours <= h:
                ans = min(ans,k)
                r = k - 1
            else:
                l = k + 1

        return ans