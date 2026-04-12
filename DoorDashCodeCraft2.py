# {
#   "order_id": "o1",
#   "restaurant_id": "r1",
#   "amount": 25,
#   "timestamp": 100
# }

from collections import deque
from typing import List, Dict, Any


class SlidingWindowRevenue:
    def __init__(self, window_size_seconds: int):
        self.window = window_size_seconds
        self.order_detail = {}
        self.restaurant_revenue = {}
        self.restaurant_events = {}
    
    def perform_cleanup(self, restaurant_id, current_time):
        order_events = self.restaurant_events[restaurant_id]
        while order_events and current_time - order_events[0][0] > self.window:
            # subtracting the actual event and ignoring others since they were already deducted while deduping.
            if self.order_detail[order_events[0][1]]["timestamp"] == order_events[0][0]:
                self.restaurant_revenue[restaurant_id] -= self.order_detail[order_events[0][1]]["amount"]
            order_events.popleft()
    def process_event(self, event):
        order_id = event["order_id"]
        restaurant_id = event["restaurant_id"]
        amount = event["amount"]
        timestamp = event["timestamp"]

        if restaurant_id not in self.restaurant_events:
            self.restaurant_events[restaurant_id] = deque()
            self.restaurant_revenue[restaurant_id] = 0

        if order_id in self.order_detail:
            prev = self.order_detail[order_id]
            if prev["timestamp"] >= timestamp:
                return

            # rollback old contribution
            prev_restaurant = prev["restaurant_id"]
            self.restaurant_revenue[prev_restaurant] -= prev["amount"]

        self.order_detail[order_id] = event
        self.restaurant_revenue[restaurant_id] += amount
        self.restaurant_events[restaurant_id].append((timestamp, order_id))

        self.perform_cleanup(restaurant_id, timestamp)
    # def process_event(self, event: Dict[str, Any]) -> None:
    #     order_id, restaurant_id, amount, timestamp = event["order_id"], event["restaurant_id"], event["amount"], event["timestamp"]
    #     if restaurant_id not in self.restaurant_events:
    #         self.restaurant_events[restaurant_id] = deque()
    #         self.restaurant_revenue[restaurant_id] = 0
    #     if order_id not in self.order_detail:
    #         self.order_detail[order_id] = event
    #         self.restaurant_revenue[restaurant_id] += amount
    #         self.restaurant_events[restaurant_id].append((timestamp, order_id))
    #     elif self.order_detail[order_id]["timestamp"] < timestamp:
    #         prev_event = self.order_detail[order_id]
    #         self.order_detail[order_id] = event
    #         self.restaurant_revenue[restaurant_id] -= prev_event["amount"]
    #         self.restaurant_revenue[restaurant_id] += amount
    #         self.restaurant_events[restaurant_id].append((timestamp, order_id))
    #     self.perform_cleanup(restaurant_id, timestamp)

    def get_revenue(self) -> Dict[str, int]:
        return self.restaurant_revenue

