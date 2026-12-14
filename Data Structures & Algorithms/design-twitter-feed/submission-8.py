class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = {} # userId -> [(time, tweetId)]
        self.followings = {} # userId -> set(following_ids)


    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweets:
            self.tweets[userId] = []
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1


    def getNewsFeed(self, userId: int) -> List[int]:
        users = [userId] + list(self.followings.get(userId, set()))
        min_heap = []
        for i in users:
            for tweet in self.tweets.get(i, [])[-10:]:
                if len(min_heap) < 10:
                    heapq.heappush(min_heap, tweet)
                else:
                    if tweet[0] > min_heap[0][0]:
                        heapq.heappop(min_heap)
                        heapq.heappush(min_heap, tweet)
        result = []
        while min_heap:
            _, tweet_id = heapq.heappop(min_heap)
            result.append(tweet_id)
        return result[::-1]


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.followings:
            self.followings[followerId] = set()
        self.followings[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followings and followeeId in self.followings[followerId]:
            self.followings[followerId].remove(followeeId)
