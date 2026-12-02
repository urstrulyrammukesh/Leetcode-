"""LeetCode 468. Validate IP Address (Medium)
Approach: Split on '.' or ':' and check every part: IPv4 = 4 decimal parts 0-255 with no leading zeros; IPv6 = 8 hex parts of 1-4 digits
Time O(n), space O(n).
"""


class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        if queryIP.count(".") == 3:
            parts = queryIP.split(".")
            if all(p.isascii() and p.isdigit() and len(p) <= 3 and (p == "0" or p[0] != "0") and int(p) <= 255 for p in parts):
                return "IPv4"
        elif queryIP.count(":") == 7:
            hexd = set("0123456789abcdefABCDEF")
            if all(1 <= len(p) <= 4 and set(p) <= hexd for p in queryIP.split(":")):
                return "IPv6"
        return "Neither"


if __name__ == "__main__":
    s = Solution()
    assert s.validIPAddress("172.16.254.1") == "IPv4"
    assert s.validIPAddress("2001:0db8:85a3:0:0:8A2E:0370:7334") == "IPv6"
    assert s.validIPAddress("256.256.256.256") == "Neither"
    assert s.validIPAddress("01.1.1.1") == "Neither"
    assert s.validIPAddress("1.1.1.") == "Neither"
    assert s.validIPAddress("2001:0db8:85a3::8A2E:0370:7334") == "Neither"
    print("lc468 ok")
