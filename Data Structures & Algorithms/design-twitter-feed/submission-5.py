import time

class Twitter:
    MAX_TWEETS = 10
    def __init__(self):
        self.following = defaultdict(set)
        self.tweets = defaultdict(lambda: deque(maxlen=self.MAX_TWEETS))

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].appendleft((time.time_ns(), tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        max_heap = []

        for sourceId in chain(self.following[userId], (userId,)):
            if sourceId not in self.tweets:
                continue

            iterator = iter(self.tweets[sourceId])
            createdTime, tweetId = next(iterator, (None, None))
            if createdTime:
                heapq.heappush_max(max_heap, (createdTime, tweetId, iterator))

        feed = []
        while max_heap and len(feed) < self.MAX_TWEETS:
            _, tweetId, iterator = heapq.heappop_max(max_heap)

            feed.append(tweetId)

            createdTime, tweetId = next(iterator, (None, None))
            if createdTime:
                heapq.heappush_max(max_heap, (createdTime, tweetId, iterator))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)