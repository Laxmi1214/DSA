class Solution:
    def mySqrt(self, x: int) -> int:
        
        if x == 0:
            return 0

        ans = 1
        l, r = 1, x
        while l <= r:
            mid = l + ( r - l) // 2
            sq = mid * mid
            sq = int(sq)
            if sq == x:
                return mid
            elif sq > x:
                r = mid - 1
            else:
                ans = mid
                l = mid + 1
        return ans

        # result = 1

        # for i in range(1, x + 1):
        #     sq = i * i
        #     if int(sq) == x:
        #         result = i
        #         break

        # return result