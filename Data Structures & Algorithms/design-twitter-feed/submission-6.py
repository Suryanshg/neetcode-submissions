class Twitter:

    def __init__(self):
        self.order = 0
        self.tweets = {} # user_id -> list of (order, tweet_id)
        self.following = {} # maps user_id -> set(people they follow)

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweets:
            self.tweets[userId] = []
        self.tweets[userId].append((self.order, tweetId))
        self.order += 1        

    def getNewsFeed(self, userId: int) -> List[int]:
        following = self.following.get(userId, [])
        users = [userId]
        for f in following:
            users.append(f)
        
        min_heap = []
        for u in users:
            for tweet in self.tweets.get(u, [])[-10:]:
                if len(min_heap) < 10:
                    heapq.heappush(min_heap, tweet)
                else:
                    if tweet[0] > min_heap[0][0]:
                        heapq.heappop(min_heap)
                        heapq.heappush(min_heap, tweet)

        result = []
        while min_heap:
            _, tweet = heapq.heappop(min_heap)
            result.append(tweet)

        return result[::-1]


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        followings = self.following.get(followerId, set())
        if not followings:
            return
        if followeeId in followings:
            followings.remove(followeeId)
        self.following[followerId] = followings
