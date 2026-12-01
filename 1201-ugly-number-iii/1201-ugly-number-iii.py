class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        ab = a * b // gcd(a, b)
        ac = a * c // gcd(a, c)
        bc = b * c // gcd(b, c)
        abc = ab * c // gcd(ab, c)

        left = 1
        right = n * min(a, b, c)

        while left < right:
            mid = (left + right) // 2

            count = (mid // a + mid // b + mid // c
                     - mid // ab - mid // ac - mid // bc
                     + mid // abc)

            if count >= n:
                right = mid
            else:
                left = mid + 1

        return left