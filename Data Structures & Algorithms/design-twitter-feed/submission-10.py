class Twitter:

    def __init__(self):
        self.order = 0
        self.tweets = {} # id -> [(order, tweet_id)]
        self.follow_map = {} # follower_id -> set of followee_ids

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweets:
            self.tweets[userId] = []
        self.tweets[userId].append((self.order, tweetId))
        self.order += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        min_heap = []
        users = {userId} | self.follow_map.get(userId, set())

        for u in users:
            for tweet in self.tweets.get(u, [])[-10:]:
                if len(min_heap) < 10:
                    heapq.heappush(min_heap, tweet)
                else:
                    if tweet[0] > min_heap[0][0]:
                        heapq.heappop(min_heap)
                        heapq.heappush(min_heap, tweet)
        feed = []
        while min_heap: 
            _, tweet_id = heapq.heappop(min_heap)
            feed.append(tweet_id)
        return feed[::-1]

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.follow_map:
            self.follow_map[followerId] = set()
        self.follow_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.follow_map and followeeId in self.follow_map[followerId]:
            self.follow_map[followerId].remove(followeeId)
