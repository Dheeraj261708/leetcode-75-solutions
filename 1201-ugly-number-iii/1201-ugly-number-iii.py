class Solution(object):
    def nthUglyNumber(self, n, a, b, c):

        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return (x * y) // gcd(x, y)

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        def count(mid):
            return (mid // a + mid // b + mid // c
                    - mid // ab - mid // ac - mid // bc
                    + mid // abc)

        low = 1
        high = n * min(a, b, c)

        while low < high:
            mid = (low + high) // 2

            if count(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low