"""
Trial Question 1: Linked List - Library Book Management System (50 Marks)
-------------------------------------------------------------------------
Implement a Singly Linked List to manage books in a library.
Each node stores: Book ID, Title, Author, and Available Copies.
Required Operations:
1. Add a new book at the end of the list (prevent duplicate Book IDs).
2. Search for a book by Book ID.
3. Issue a book (decrease available copies by 1; handle 0 copies boundary).
4. Return a book (increase available copies by 1).
5. Remove a book by Book ID (handle head, middle, tail, and missing ID).
6. Display all books (handle empty list boundary).
"""


# Node class representing a single book record in the linked list
class BookNode:
    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id    # Unique identifier for the book
        self.title = title        # Title of the book
        self.author = author      # Author's name
        self.copies = copies      # Number of available copies
        self.next = None          # Pointer to the next BookNode (None by default)


# Linked List class to manage the collection of BookNodes
class LibraryList:
    def __init__(self):
        self.head = None          # Initialize an empty list (head is None)

    # Search for a book by book_id; returns the BookNode if found, else None
    def search_book(self, book_id):
        cur = self.head           # Start traversal from the head
        while cur:                # Traverse until the end of the list
            if cur.book_id == book_id:
                return cur        # Return the matching node
            cur = cur.next        # Move to the next node
        return None               # Book ID not found

    # Add a new book at the end of the list (O(n) time)
    def add_book(self, book_id, title, author, copies):
        # Boundary check: copies cannot be negative
        if copies < 0:
            print("Invalid copies count. Must be >= 0.")
            return
        # Boundary check: avoid duplicate Book IDs
        if self.search_book(book_id) is not None:
            print(f"Book ID {book_id} already exists.")
            return

        new_node = BookNode(book_id, title, author, copies)
        if self.head is None:     # Boundary case: list is currently empty
            self.head = new_node  # New node becomes the head
            return

        cur = self.head
        while cur.next:           # Traverse to the last node
            cur = cur.next
        cur.next = new_node       # Link the last node to the new node

    # Issue a book (decrement available copies if copies > 0)
    def issue_book(self, book_id):
        book = self.search_book(book_id)
        if book is None:          # Boundary case: book does not exist
            print(f"Book ID {book_id} not found.")
            return
        if book.copies == 0:      # Boundary case: no copies left to issue
            print(f"Cannot issue '{book.title}': Out of stock.")
            return
        book.copies -= 1
        print(f"Issued '{book.title}'. Remaining copies: {book.copies}")

    # Return a book (increment available copies)
    def return_book(self, book_id):
        book = self.search_book(book_id)
        if book is None:          # Boundary case: book does not exist
            print(f"Book ID {book_id} not found.")
            return
        book.copies += 1
        print(f"Returned '{book.title}'. Available copies: {book.copies}")

    # Remove a book node by book_id
    def remove_book(self, book_id):
        cur = self.head
        prev = None               # Tracks the node before 'cur'

        while cur:
            if cur.book_id == book_id:
                if prev is None:  # Boundary case: deleting the head node
                    self.head = cur.next
                else:             # Deleting a middle or tail node
                    prev.next = cur.next
                print(f"Removed book ID {book_id} ('{cur.title}').")
                return True
            prev = cur            # Advance prev and cur pointers
            cur = cur.next

        print(f"Book ID {book_id} not found. Cannot remove.")
        return False

    # Display all books in a formatted table
    def display_books(self):
        if self.head is None:     # Boundary case: empty library list
            print("Library is empty.")
            return
        print(f"{'ID':<6}{'Title':<22}{'Author':<18}{'Copies':<6}")
        print("-" * 52)
        cur = self.head
        while cur:
            print(f"{cur.book_id:<6}{cur.title:<22}{cur.author:<18}{cur.copies:<6}")
            cur = cur.next


# ---- Demo Execution ----
if __name__ == "__main__":
    lib = LibraryList()

    # Boundary test: displaying an empty list
    lib.display_books()

    # Adding books
    lib.add_book(201, "Clean Code", "Robert Martin", 3)
    lib.add_book(202, "DSA in Python", "Michael Goodrich", 1)
    lib.add_book(203, "The Pragmatic Prog", "Andrew Hunt", 2)
    lib.add_book(202, "Duplicate Book", "Unknown", 1)  # Boundary: duplicate ID

    print("\nAll Library Books:")
    lib.display_books()

    # Issuing & returning books
    print()
    lib.issue_book(202)           # Copies go from 1 -> 0
    lib.issue_book(202)           # Boundary: out of stock
    lib.return_book(202)          # Copies go from 0 -> 1

    # Searching
    found = lib.search_book(201)
    print("\nSearch 201:", found.title if found else "Not found")

    # Removing head node (201) and non-existent node (999)
    print()
    lib.remove_book(201)
    lib.remove_book(999)          # Boundary: missing ID

    print("\nFinal Library Books:")
    lib.display_books()
