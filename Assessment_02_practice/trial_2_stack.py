"""
Trial Question 2: Stack - Browser Navigation History (50 Marks)
---------------------------------------------------------------
Implement a Stack (LIFO) to simulate a web browser's navigation history.
Required Operations:
1. visit(url) - Push a new URL onto the history stack.
2. back() - Pop the current page and return to the previous page (handle empty / single-page boundary).
3. current_page() - Peek at the top URL without removing it.
4. search_history(url) - Check if a URL is in the current history stack.
5. total_pages() - Return the number of pages in the history.
6. display_history() - Print all visited pages from most recent (top) to oldest (bottom).
"""


# Stack class using a Python list to store visited URLs in LIFO order
class BrowserHistory:
    def __init__(self):
        self.stack = []           # Underlying list acting as the stack

    # Push a new URL onto the top of the stack (O(1) time)
    def visit(self, url):
        if not url:               # Boundary check: ignore empty URL strings
            print("Invalid URL.")
            return
        self.stack.append(url)    # Append adds to the top of the stack
        print(f"Visited: {url}")

    # Peek at the current (topmost) page without removing it (O(1) time)
    def current_page(self):
        if not self.stack:        # Boundary case: stack is empty
            print("No pages in history.")
            return None
        return self.stack[-1]     # Last element in the list is the top of the stack

    # Pop the current page to go back to the previous page (O(1) time)
    def back(self):
        if not self.stack:        # Boundary case: no history at all
            print("History is empty. Cannot go back.")
            return None
        if len(self.stack) == 1:  # Boundary case: already at the first/home page
            print(f"Already at the oldest page ({self.stack[0]}). Cannot go back further.")
            return None
        removed = self.stack.pop()  # Remove the current page from the top
        print(f"Went back from '{removed}' -> Now at '{self.stack[-1]}'")
        return self.stack[-1]

    # Linear search to check if a URL exists in the history stack (O(n) time)
    def search_history(self, url):
        return url in self.stack

    # Return total number of pages currently in the stack (O(1) time)
    def total_pages(self):
        return len(self.stack)

    # Display the stack from top (most recent) to bottom (oldest)
    def display_history(self):
        if not self.stack:        # Boundary case: empty stack
            print("Browser history is empty.")
            return
        print("History (Most Recent -> Oldest):")
        for idx, url in enumerate(reversed(self.stack), start=1):
            print(f"  {idx}. {url}")


# ---- Demo Execution ----
if __name__ == "__main__":
    bh = BrowserHistory()

    # Boundary tests on empty stack
    bh.current_page()
    bh.back()

    # Visit pages
    print()
    bh.visit("https://google.com")
    bh.visit("https://github.com")
    bh.visit("https://docs.python.org")
    bh.visit("https://stackoverflow.com")

    print("\nCurrent page:", bh.current_page())
    print("Total pages:", bh.total_pages())
    bh.display_history()

    # Navigate back
    print()
    bh.back()
    bh.back()

    # Search history
    print("\nSearch 'github.com':", "Found" if bh.search_history("https://github.com") else "Not found")
    print("Search 'stackoverflow.com':", "Found" if bh.search_history("https://stackoverflow.com") else "Not found")

    # Go back to the oldest page and test single-page boundary
    print()
    bh.back()
    bh.back()                     # Boundary: only 1 page left

    print("\nFinal History:")
    bh.display_history()
