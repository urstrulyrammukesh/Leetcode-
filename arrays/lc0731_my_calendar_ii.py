"""LeetCode 731. My Calendar II (Medium)
Approach: Keep all bookings and their pairwise overlaps; a new booking fails if it hits an existing overlap
Time O(n) per booking, space O(n).
"""


class MyCalendarTwo:
    def __init__(self):
        self.booked = []
        self.overlaps = []

    def book(self, startTime: int, endTime: int) -> bool:
        for s, e in self.overlaps:
            if startTime < e and s < endTime:
                return False
        for s, e in self.booked:
            if startTime < e and s < endTime:
                self.overlaps.append((max(s, startTime), min(e, endTime)))
        self.booked.append((startTime, endTime))
        return True


if __name__ == "__main__":
    cal = MyCalendarTwo()
    assert [cal.book(10, 20), cal.book(50, 60), cal.book(10, 40), cal.book(5, 15), cal.book(5, 10), cal.book(25, 55)] == [True, True, True, False, True, True]
    print("lc731 ok")
