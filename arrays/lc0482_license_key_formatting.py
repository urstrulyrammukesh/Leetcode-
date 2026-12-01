"""LeetCode 482. License Key Formatting (Easy)
Approach: Drop dashes and upper-case; the first group takes len % k letters (or k), every later group k
Time O(n), space O(n).
"""


class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        chars = s.replace("-", "").upper()
        first = len(chars) % k or k
        groups = [chars[:first]] + [chars[i:i + k] for i in range(first, len(chars), k)]
        return "-".join(g for g in groups if g)


if __name__ == "__main__":
    s = Solution()
    assert s.licenseKeyFormatting("5F3Z-2e-9-w", 4) == "5F3Z-2E9W"
    assert s.licenseKeyFormatting("2-5g-3-J", 2) == "2-5G-3J"
    assert s.licenseKeyFormatting("---", 3) == ""
    print("lc482 ok")
