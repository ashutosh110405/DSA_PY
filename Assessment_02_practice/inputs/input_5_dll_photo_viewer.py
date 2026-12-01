"""
User-Input Example 5: Doubly Linked List - Photo Gallery Viewer
---------------------------------------------------------------
Interactive menu-driven Doubly Linked List where all photo names and
navigation commands are accepted from the user.
Operations:
1. Add a photo at the end
2. Move to next photo
3. Move to previous photo
4. Delete a photo by name
5. Display all photos forward (First -> Last)
6. Display all photos backward (Last -> First)
"""


class PhotoNode:
    def __init__(self, name):
        self.name = name
        self.prev = None
        self.next = None


class PhotoGallery:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def add_photo(self, name):
        if not name:
            print("Photo name cannot be empty.")
            return
        new_node = PhotoNode(name)
        if self.head is None:
            self.head = self.tail = self.current = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
        print(f"Added photo: '{name}'")

    def next_photo(self):
        if self.current is None:
            print("Gallery is empty.")
            return
        if self.current.next is None:
            print(f"Already at the last photo: '{self.current.name}'")
            return
        self.current = self.current.next
        print(f"Viewing next photo: '{self.current.name}'")

    def prev_photo(self):
        if self.current is None:
            print("Gallery is empty.")
            return
        if self.current.prev is None:
            print(f"Already at the first photo: '{self.current.name}'")
            return
        self.current = self.current.prev
        print(f"Viewing previous photo: '{self.current.name}'")

    def delete_photo(self, name):
        cur = self.head
        while cur:
            if cur.name == name:
                if cur.prev:
                    cur.prev.next = cur.next
                else:
                    self.head = cur.next

                if cur.next:
                    cur.next.prev = cur.prev
                else:
                    self.tail = cur.prev

                if self.current == cur:
                    self.current = cur.next if cur.next else cur.prev

                print(f"Deleted photo: '{name}'")
                return
            cur = cur.next
        print(f"Photo '{name}' not found.")

    def display_forward(self):
        if self.head is None:
            print("Gallery is empty.")
            return
        cur = self.head
        items = []
        while cur:
            marker = " [CURRENT]" if cur == self.current else ""
            items.append(f"{cur.name}{marker}")
            cur = cur.next
        print("Forward:  " + " <-> ".join(items))

    def display_backward(self):
        if self.tail is None:
            print("Gallery is empty.")
            return
        cur = self.tail
        items = []
        while cur:
            marker = " [CURRENT]" if cur == self.current else ""
            items.append(f"{cur.name}{marker}")
            cur = cur.prev
        print("Backward: " + " <-> ".join(items))


if __name__ == "__main__":
    gallery = PhotoGallery()

    while True:
        print("\n=== Photo Gallery Menu (Doubly Linked List) ===")
        print("1. Add Photo")
        print("2. Next Photo")
        print("3. Previous Photo")
        print("4. Delete Photo by Name")
        print("5. Display Forward")
        print("6. Display Backward")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            name = input("Enter photo name (e.g., sunset.jpg): ").strip()
            gallery.add_photo(name)

        elif choice == "2":
            gallery.next_photo()

        elif choice == "3":
            gallery.prev_photo()

        elif choice == "4":
            name = input("Enter photo name to delete: ").strip()
            gallery.delete_photo(name)

        elif choice == "5":
            gallery.display_forward()

        elif choice == "6":
            gallery.display_backward()

        elif choice == "7":
            print("Exiting Photo Gallery.")
            break

        else:
            print("Invalid choice. Please select 1 to 7.")
