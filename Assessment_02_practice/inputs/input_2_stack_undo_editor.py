"""
User-Input Example 2: Stack - Text Editor Undo System
-----------------------------------------------------
Interactive menu-driven Stack (LIFO) where all actions/text are entered by the user.
Operations:
1. type_action(text) - Push a new edit/action onto the undo stack.
2. undo() - Pop the most recent action (handles empty stack boundary).
3. peek_last_action() - View the most recent action without removing it.
4. search_action(keyword) - Check if any saved action contains a keyword.
5. total_actions() - Return number of actions in the stack.
6. display_stack() - Print all actions from top (most recent) to bottom (oldest).
"""


class TextEditorUndoStack:
    def __init__(self):
        self.stack = []

    def push_action(self, action):
        if not action:
            print("Empty action cannot be pushed.")
            return
        self.stack.append(action)
        print(f"Recorded action: '{action}'")

    def undo(self):
        if not self.stack:
            print("Nothing to undo. Stack is empty.")
            return None
        undone = self.stack.pop()
        print(f"Undid action: '{undone}'")
        return undone

    def peek(self):
        if not self.stack:
            print("Stack is empty.")
            return None
        return self.stack[-1]

    def search_action(self, keyword):
        matches = [act for act in reversed(self.stack) if keyword.lower() in act.lower()]
        return matches

    def total_actions(self):
        return len(self.stack)

    def display(self):
        if not self.stack:
            print("Undo stack is empty.")
            return
        print("\n--- Undo Stack (Top -> Bottom) ---")
        for idx, action in enumerate(reversed(self.stack), start=1):
            print(f"  {idx}. {action}")


if __name__ == "__main__":
    editor = TextEditorUndoStack()

    while True:
        print("\n=== Text Editor Undo Menu (Stack) ===")
        print("1. Perform / Push Action")
        print("2. Undo Last Action (Pop)")
        print("3. Peek Last Action")
        print("4. Search Action by Keyword")
        print("5. Total Actions")
        print("6. Display Stack")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            act = input("Enter edit/action description: ").strip()
            editor.push_action(act)

        elif choice == "2":
            editor.undo()

        elif choice == "3":
            top = editor.peek()
            if top is not None:
                print(f"Most recent action: '{top}'")

        elif choice == "4":
            kw = input("Enter keyword to search: ").strip()
            results = editor.search_action(kw)
            if results:
                print("Matching actions:", results)
            else:
                print("No matching actions found.")

        elif choice == "5":
            print(f"Total actions in stack: {editor.total_actions()}")

        elif choice == "6":
            editor.display()

        elif choice == "7":
            print("Exiting Undo Stack Demo.")
            break

        else:
            print("Invalid choice. Please select 1 to 7.")
