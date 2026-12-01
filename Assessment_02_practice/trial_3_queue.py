"""
Trial Question 3: Queue - Drive-Thru Order Queue (50 Marks)
-----------------------------------------------------------
Implement a FIFO Queue (using collections.deque) for a restaurant drive-thru.
Each order stores: Order ID, Customer Name, and Item.
Required Operations:
1. place_order(order_id, customer, item) - Enqueue a new order at the rear.
2. serve_order() - Dequeue the front order (handle empty queue boundary).
3. peek_next() - View the next order to be served without removing it.
4. cancel_order(order_id) - Remove a specific order by ID if still waiting.
5. count_orders() - Return the number of pending orders.
6. display_queue() - Display all pending orders from front to rear.
"""

from collections import deque


# Queue class managing drive-thru orders in First-In, First-Out (FIFO) order
class DriveThruQueue:
    def __init__(self, max_capacity=10):
        self.queue = deque()          # Double-ended queue for O(1) append and popleft
        self.max_capacity = max_capacity  # Maximum allowed pending orders

    # Enqueue a new order at the rear of the queue (O(1) time)
    def place_order(self, order_id, customer, item):
        # Boundary check: prevent queue overflow if capacity is reached
        if len(self.queue) >= self.max_capacity:
            print(f"Queue full! Cannot accept Order {order_id}.")
            return
        # Boundary check: avoid duplicate Order IDs
        for oid, _, _ in self.queue:
            if oid == order_id:
                print(f"Order ID {order_id} already exists in queue.")
                return
        self.queue.append((order_id, customer, item))
        print(f"Order placed: #{order_id} - {customer} ({item})")

    # Peek at the front order without removing it (O(1) time)
    def peek_next(self):
        if not self.queue:            # Boundary case: empty queue
            print("No pending orders.")
            return None
        oid, customer, item = self.queue[0]
        print(f"Next to serve: #{oid} - {customer} ({item})")
        return self.queue[0]

    # Dequeue and serve the frontmost order (O(1) time)
    def serve_order(self):
        if not self.queue:            # Boundary case: underflow / empty queue
            print("Queue is empty. No orders to serve.")
            return None
        oid, customer, item = self.queue.popleft()  # Remove from the front
        print(f"Served Order #{oid}: {customer} - {item}")
        return (oid, customer, item)

    # Cancel a specific pending order by order_id (O(n) time)
    def cancel_order(self, order_id):
        for order in self.queue:
            if order[0] == order_id:
                self.queue.remove(order)  # Remove the matched tuple
                print(f"Cancelled Order #{order_id} ({order[1]}).")
                return True
        print(f"Order #{order_id} not found.")
        return False

    # Return number of orders currently waiting (O(1) time)
    def count_orders(self):
        return len(self.queue)

    # Display all orders from front to rear
    def display_queue(self):
        if not self.queue:            # Boundary case: empty queue
            print("No pending orders in the queue.")
            return
        print(f"{'Order#':<8}{'Customer':<14}{'Item':<18}")
        print("-" * 40)
        for oid, customer, item in self.queue:
            print(f"{oid:<8}{customer:<14}{item:<18}")


# ---- Demo Execution ----
if __name__ == "__main__":
    dt = DriveThruQueue(max_capacity=5)

    # Boundary test: serving and peeking on an empty queue
    dt.serve_order()
    dt.peek_next()

    # Placing orders
    print()
    dt.place_order(101, "Aarav", "Veg Burger")
    dt.place_order(102, "Priya", "Pasta Bowl")
    dt.place_order(103, "Kabir", "Cold Coffee")
    dt.place_order(104, "Meera", "Club Sandwich")
    dt.place_order(102, "Duplicate", "Fries")  # Boundary: duplicate order ID

    print("\nPending Orders (Front to Rear):")
    dt.display_queue()
    print("Total pending:", dt.count_orders())

    # Peek and serve
    print()
    dt.peek_next()
    dt.serve_order()

    # Cancel an existing order and a non-existent order
    dt.cancel_order(103)
    dt.cancel_order(999)              # Boundary: missing order ID

    print("\nRemaining Orders:")
    dt.display_queue()
    print("Total pending:", dt.count_orders())
