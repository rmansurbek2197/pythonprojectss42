class FollowerAnalyzer:
    def __init__(self, followers, following):
        self.followers = followers
        self.following = following

    def count_followers(self):
        return len(self.followers)

    def count_following(self):
        return len(self.following)

    def mutual_followers(self):
        return len(set(self.followers) & set(self.following))

    def non_mutual_followers(self):
        return len(set(self.followers) - set(self.following))

    def non_mutual_following(self):
        return len(set(self.following) - set(self.followers))

    def follower_to_following_ratio(self):
        if self.count_following() == 0:
            return 0
        return self.count_followers() / self.count_following()

    def following_to_follower_ratio(self):
        if self.count_followers() == 0:
            return 0
        return self.count_following() / self.count_followers()

class SocialMediaUser:
    def __init__(self, username, followers, following):
        self.username = username
        self.followers = followers
        self.following = following
        self.analyzer = FollowerAnalyzer(followers, following)

    def __str__(self):
        return f"User: {self.username}"

    def display_stats(self):
        print(f"Followers: {self.analyzer.count_followers()}")
        print(f"Following: {self.analyzer.count_following()}")
        print(f"Mutual Followers: {self.analyzer.mutual_followers()}")
        print(f"Non-Mutual Followers: {self.analyzer.non_mutual_followers()}")
        print(f"Non-Mutual Following: {self.analyzer.non_mutual_following()}")
        print(f"Follower to Following Ratio: {self.analyzer.follower_to_following_ratio()}")
        print(f"Following to Follower Ratio: {self.analyzer.following_to_follower_ratio()}")

user1 = SocialMediaUser("user1", ["user2", "user3", "user4"], ["user2", "user3", "user5"])
user2 = SocialMediaUser("user2", ["user1", "user3", "user5"], ["user1", "user3", "user4"])
user1.display_stats()
user2.display_stats()