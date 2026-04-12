# event -> { order_id: 1, restaurant_id: 1, amount: 100, timestamp: 100 }
# Return total revenue per restaurant.
# Order ids are unique across the system, therefore don't have to worry about storing them at restaurant level and global level is fine.

def revenue_per_restaurant(events):
    revenue = {}
    latest_order = {}

    for event in events:
        order_id = event["order_id"]
        restaurant_id = event["restaurant_id"]
        amount = event["amount"]
        timestamp = event["timestamp"]

        if order_id in latest_order:
            prev = latest_order[order_id]
            if prev["timestamp"] >= timestamp:
                continue

            revenue[prev["restaurant_id"]] -= prev["amount"]

        latest_order[order_id] = event
        revenue[restaurant_id] = revenue.get(restaurant_id, 0) + amount

    return revenue
