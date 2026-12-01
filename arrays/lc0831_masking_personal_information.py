"""LeetCode 831. Masking Personal Information (Medium)
Approach: Email: lower-case, keep first and last letter of the name. Phone: keep the last 4 digits and mask the country code by digit count
Time O(n), space O(n).
"""


class Solution:
    def maskPII(self, s: str) -> str:
        if "@" in s:
            name, domain = s.lower().split("@")
            return name[0] + "*****" + name[-1] + "@" + domain
        digits = [c for c in s if c.isdigit()]
        local = "***-***-" + "".join(digits[-4:])
        extra = len(digits) - 10
        return local if extra == 0 else "+" + "*" * extra + "-" + local


if __name__ == "__main__":
    s = Solution()
    assert s.maskPII("LeetCode@LeetCode.com") == "l*****e@leetcode.com"
    assert s.maskPII("AB@qq.com") == "a*****b@qq.com"
    assert s.maskPII("1(234)567-890") == "***-***-7890"
    assert s.maskPII("86-(10)12345678") == "+**-***-***-5678"
    print("lc831 ok")
