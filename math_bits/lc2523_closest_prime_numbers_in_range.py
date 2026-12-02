"""LeetCode 2523. Closest Prime Numbers in Range (Medium)
Approach: Sieve of Eratosthenes up to right, then scan consecutive primes in [left, right] for the smallest gap
Time O(right log log right), space O(right).
"""


class Solution:
    def closestPrimes(self, left: int, right: int) -> list[int]:
        sieve = bytearray([1]) * (right + 1)
        sieve[0] = 0
        if right >= 1:
            sieve[1] = 0
        for i in range(2, int(right ** 0.5) + 1):
            if sieve[i]:
                sieve[i * i::i] = bytearray(len(range(i * i, right + 1, i)))
        best, prev = [-1, -1], -1
        for x in range(left, right + 1):
            if sieve[x]:
                if prev != -1 and (best[0] == -1 or x - prev < best[1] - best[0]):
                    best = [prev, x]
                prev = x
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.closestPrimes(10, 19) == [11, 13] and s.closestPrimes(4, 6) == [-1, -1] and s.closestPrimes(1, 3) == [2, 3]
    print("lc2523 ok")
