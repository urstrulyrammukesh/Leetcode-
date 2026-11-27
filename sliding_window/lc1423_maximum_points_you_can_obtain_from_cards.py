"""LeetCode 1423. Maximum Points You Can Obtain from Cards (Medium)
Approach: Taking k cards from the ends leaves a middle window of n - k cards untouched.
Maximise the taken sum = total - (minimum sum of a window of length n - k).
Hinglish: jo cards bachte hain wo beech ka ek window hai; us window ka sum sabse chhota rakho.
Time O(n), space O(1).
"""


class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n, total = len(cardPoints), sum(cardPoints)
        w = n - k
        if w == 0:
            return total
        window = best = sum(cardPoints[:w])
        for i in range(w, n):
            window += cardPoints[i] - cardPoints[i - w]
            best = min(best, window)
        return total - best


if __name__ == "__main__":
    s = Solution()
    assert s.maxScore([1, 2, 3, 4, 5, 6, 1], 3) == 12
    assert s.maxScore([2, 2, 2], 2) == 4
    assert s.maxScore([9, 7, 7, 9, 7, 7, 9], 7) == 55
    assert s.maxScore([1, 1000, 1], 1) == 1
    assert s.maxScore([1, 79, 80, 1, 1, 1, 200, 1], 3) == 202
    print("lc1423 ok")
