"""LeetCode 2043. Simple Bank System (Medium)
Approach: Validate account numbers and balances before every operation; accounts are 1-indexed
Time O(1) per call, space O(n).
"""


class Bank:
    def __init__(self, balance: list[int]):
        self.b = balance

    def _ok(self, a):
        return 1 <= a <= len(self.b)

    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if not (self._ok(account1) and self._ok(account2)) or self.b[account1 - 1] < money:
            return False
        self.b[account1 - 1] -= money
        self.b[account2 - 1] += money
        return True

    def deposit(self, account: int, money: int) -> bool:
        if not self._ok(account):
            return False
        self.b[account - 1] += money
        return True

    def withdraw(self, account: int, money: int) -> bool:
        if not self._ok(account) or self.b[account - 1] < money:
            return False
        self.b[account - 1] -= money
        return True


if __name__ == "__main__":
    b = Bank([10, 100, 20, 50, 30])
    assert b.withdraw(3, 10) and b.transfer(5, 1, 20) and b.deposit(5, 20)
    assert not b.transfer(3, 4, 15) and not b.withdraw(10, 50)
    print("lc2043 ok")
