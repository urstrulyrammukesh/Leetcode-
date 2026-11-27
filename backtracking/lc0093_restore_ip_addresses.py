"""LeetCode 93. Restore IP Addresses (Medium)
Approach: Backtracking: pick 1 to 3 digits for each of the 4 parts. A part is valid when it is
at most 255 and has no leading zero (except "0" itself). Prune when too few or too many digits remain.
Hinglish: string ko 4 tukdon mein kaato; har tukda 0-255 ho aur "01" jaisa leading zero na ho.
Time O(3^4 * n) = O(n), space O(1) besides the output.
"""


class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        res = []

        def go(start, parts):
            left = len(s) - start
            if len(parts) == 4:
                if left == 0:
                    res.append(".".join(parts))
                return
            need = 4 - len(parts)
            if left < need or left > 3 * need:
                return
            for size in (1, 2, 3):
                part = s[start:start + size]
                if len(part) < size or (size > 1 and part[0] == "0") or int(part) > 255:
                    break
                go(start + size, parts + [part])

        go(0, [])
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.restoreIpAddresses("25525511135")) == ["255.255.11.135", "255.255.111.35"]
    assert sol.restoreIpAddresses("0000") == ["0.0.0.0"]
    assert sorted(sol.restoreIpAddresses("101023")) == sorted(
        ["1.0.10.23", "1.0.102.3", "10.1.0.23", "10.10.2.3", "101.0.2.3"])
    assert sol.restoreIpAddresses("1111111111111") == []
    print("lc93 ok")
