# users are coming in -> (user, timestamp)
# we want to deny user if >3lakhs users in 30s
from heapq import heappush, heappop
from datetime import datetime
from collections import Counter, deque

class RateLimit:
    def __init__(self):
        self.users = deque()
        self.count = Counter()
        self.max_user_count = 3 * 10 ** 5

    def user_login_logout(self, user_id: string, timestamp: string) -> bool: # n users comein -> O(n) time # O(n) space
        if not user_rate_limit(timestamp):
            return False # user can't login
        # append O(1)
        heappush(self.users, (timestamp, user_id))
        self.count[user_id] += 1
        return True # user should be able to login
    
    def user_rate_limit(self, timestamp: string) -> bool: # n entries
        while self.users: # O(n)
            time, first_user_id = self.users[0]
            if (datetime(timestamp) - datetime(time)).toSeconds() > 30:
                self.count[first_user_id] -= 1
                if self.count[first_user_id]:
                    del self.count[first_user_id]
                heappop(self.users) # O(1)
            else:
                break
        return len(self.count) < self.max_user_count
