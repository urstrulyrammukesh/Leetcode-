"""LeetCode 89. Gray Code (Medium)
Approach: The i-th Gray code is i ^ (i >> 1); neighbouring values differ in exactly one bit,
and so do the last and the first.
Time O(2^n), space O(1) besides the output.
"""


class Solution:
    def grayCode(self, n: int) -> list[int]:
        return [i ^ (i >> 1) for i in range(1 << n)]


def valid(seq, n):
    if seq[0] != 0 or len(seq) != 1 << n or len(set(seq)) != len(seq):
        return False
    return all(bin(seq[i] ^ seq[(i + 1) % len(seq)]).count("1") == 1 for i in range(len(seq)))


if __name__ == "__main__":
    s = Solution()
    assert s.grayCode(2) == [0, 1, 3, 2]
    assert s.grayCode(1) == [0, 1]
    for n in range(1, 9):
        assert valid(s.grayCode(n), n)
    print("lc89 ok")
