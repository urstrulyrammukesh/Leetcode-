"""LeetCode 204. Count Primes (Medium)
Approach: Sieve of Eratosthenes: for every prime p up to sqrt(n), cross out p*p, p*p + p, ...
(smaller multiples were crossed out by smaller primes). Count what is left.
Time O(n log log n), space O(n).
"""


class Solution:
    def countPrimes(self, n: int) -> int:
        if n < 3:
            return 0
        is_prime = bytearray([1]) * n
        is_prime[0] = is_prime[1] = 0
        p = 2
        while p * p < n:
            if is_prime[p]:
                is_prime[p * p : n : p] = bytes(len(range(p * p, n, p)))
            p += 1
        return sum(is_prime)


if __name__ == "__main__":
    s = Solution()
    assert s.countPrimes(10) == 4
    assert s.countPrimes(0) == 0
    assert s.countPrimes(1) == 0
    assert s.countPrimes(2) == 0
    assert s.countPrimes(3) == 1
    assert s.countPrimes(100) == 25
    assert s.countPrimes(5 * 10**6) == 348513
    print("lc204 ok")
