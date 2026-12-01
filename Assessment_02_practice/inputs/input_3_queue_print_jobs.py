"""
User-Input Example 3: Queue - Printer Spooler (Print Job Queue)
-----------------------------------------------------------------
Interactive menu-driven FIFO Queue using collections.deque where all values
(capacity, job ID, document name, page count) are entered by the user.
Operations:
1. add_job(job_id, doc_name, pages) - Enqueue a print job at the rear.
2. process_job() - Dequeue and print the front job (handles empty queue).
3. peek_next_job() - View the next job to be printed.
4. cancel_job(job_id) - Remove a specific pending job by ID.
5. count_jobs() - Return number of pending print jobs.
6. display_queue() - Display all pending jobs from front to rear.
"""

from collections import deque


class PrinterQueue:
    def __init__(self, max_capacity=10):
        self.queue = deque()
        self.max_capacity = max_capacity

    def add_job(self, job_id, doc_name, pages):
        if len(self.queue) >= self.max_capacity:
            print(f"Printer queue is full (max {self.max_capacity}). Cannot add Job #{job_id}.")
            return
        if pages <= 0:
            print("Page count must be greater than 0.")
            return
        for jid, _, _ in self.queue:
            if jid == job_id:
                print(f"Job ID {job_id} already exists in queue.")
                return
        self.queue.append((job_id, doc_name, pages))
        print(f"Enqueued: Job #{job_id} - '{doc_name}' ({pages} pages)")

    def process_job(self):
        if not self.queue:
            print("Queue is empty. No print jobs to process.")
            return None
        job_id, doc_name, pages = self.queue.popleft()
        print(f"Printing & Completed: Job #{job_id} - '{doc_name}' ({pages} pages)")
        return (job_id, doc_name, pages)

    def peek_next(self):
        if not self.queue:
            print("Queue is empty.")
            return None
        return self.queue[0]

    def cancel_job(self, job_id):
        for i, (jid, doc_name, _) in enumerate(self.queue):
            if jid == job_id:
                del self.queue[i]
                print(f"Cancelled Job #{job_id} ('{doc_name}').")
                return True
        print(f"Job ID {job_id} not found in queue.")
        return False

    def count_jobs(self):
        return len(self.queue)

    def display_queue(self):
        if not self.queue:
            print("No pending print jobs.")
            return
        print("\n--- Pending Print Jobs (Front -> Rear) ---")
        for idx, (jid, doc_name, pages) in enumerate(self.queue, start=1):
            print(f"  {idx}. Job #{jid} | {doc_name} | {pages} pages")


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")


if __name__ == "__main__":
    cap = get_int("Enter maximum printer queue capacity (e.g., 5): ")
    pq = PrinterQueue(max_capacity=max(1, cap))

    while True:
        print("\n=== Printer Job Queue Menu (FIFO Queue) ===")
        print("1. Add Print Job (Enqueue)")
        print("2. Process Next Job (Dequeue)")
        print("3. Peek Next Job")
        print("4. Cancel Job by ID")
        print("5. Count Pending Jobs")
        print("6. Display Queue")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            jid = get_int("Enter Job ID: ")
            doc = input("Enter Document Name: ").strip()
            pages = get_int("Enter Number of Pages: ")
            pq.add_job(jid, doc, pages)

        elif choice == "2":
            pq.process_job()

        elif choice == "3":
            nxt = pq.peek_next()
            if nxt:
                print(f"Next to print: Job #{nxt[0]} - '{nxt[1]}' ({nxt[2]} pages)")

        elif choice == "4":
            jid = get_int("Enter Job ID to cancel: ")
            pq.cancel_job(jid)

        elif choice == "5":
            print(f"Pending jobs: {pq.count_jobs()}")

        elif choice == "6":
            pq.display_queue()

        elif choice == "7":
            print("Exiting Printer Queue.")
            break

        else:
            print("Invalid choice. Please select 1 to 7.")
