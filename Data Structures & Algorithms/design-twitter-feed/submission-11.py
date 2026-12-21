class Twitter:

    def __init__(self):
        self.order = 0
        self.tweets = {} # user_id -> [(order, tweet_ids)]
        self.follows = {} # user_id -> set(following1, following2, ...)

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweets:
            self.tweets[userId] = []
        self.tweets[userId].append((self.order, tweetId))
        self.order += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        users = {userId} | self.follows.get(userId, set())
        min_heap = []
        for user in users:
            for tweet in self.tweets.get(user, [])[-10:]:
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
        if followerId not in self.follows:
            self.follows[followerId] = set()
        self.follows[followerId].add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.follows and followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)
