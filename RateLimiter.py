from abc import ABC, abstractmethod
from datetime import datetime, timedelta
from collections import deque

class RateLimiter(ABC):
    @abstractmethod
    def allow_request(self):
        pass

class WindowCounterRateLimiter(RateLimiter):
    def __init__(self, max_requests: int):
        self.max_requests = max_requests
        self.window = deque()
    
    def construct_prev_time(self, hour, minute):
        if minute == 0:
            if hour == 0:
                return 23, 59
            return hour - 1, 59
        return hour, minute - 1

    def allow_request(self):
        current_time = datetime.now()
        cur_time, prev_time = (current_time.hour, current_time.minute), self.construct_prev_time(current_time.hour, current_time.minute)
        percentage = current_time.second / 60
        while self.window:
            count, time = self.window[0]
            if (time.hour, time.minute) not in [cur_time, prev_time]:
                self.window.popleft()
            else:
                break
        if not self.window or self.window[-1] != cur_time:
            self.window.append((1, cur_time))
        else:
            self.window[-1] = (self.window[-1][0] + 1, cur_time)
        total_requests = self.window[-1][0]
        if len(self.window) > 1:
            total_requests += (1 - percentage) * self.window[0][0]
        return self.max_requests > total_requests
