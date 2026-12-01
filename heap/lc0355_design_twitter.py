"""LeetCode 355. Design Twitter (Medium)
Approach: Store (time, tweet) per user; the feed is the 10 newest among the last 10 tweets of the user and everyone they follow
Time O(f log f) per feed where f is the number of followees, space O(tweets + follows).
"""
import heapq
from collections import defaultdict


class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        users = self.following[userId] | {userId}
        recent = heapq.nlargest(10, (t for u in users for t in self.tweets[u][-10:]))
        return [tweet for _, tweet in recent]

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)


if __name__ == "__main__":
    tw = Twitter()
    tw.postTweet(1, 5)
    assert tw.getNewsFeed(1) == [5]
    tw.follow(1, 2)
    tw.postTweet(2, 6)
    assert tw.getNewsFeed(1) == [6, 5]
    tw.unfollow(1, 2)
    assert tw.getNewsFeed(1) == [5]
    print("lc355 ok")
