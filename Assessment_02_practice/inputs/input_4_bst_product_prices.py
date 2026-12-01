"""
User-Input Example 4: Binary Search Tree - Product Price Analyzer
------------------------------------------------------------------
Interactive menu-driven BST where all product prices and queries are accepted from the user.
Operations:
1. Insert a price (or multiple space-separated prices)
2. Display prices in ascending order (inorder traversal)
3. Find lowest and highest price (handles empty tree)
4. Search for a specific price
5. Count prices within a user-specified range [low, high]
6. Delete a price (handles leaf, 1 child, 2 children via inorder successor)
7. Calculate average price
"""


class PriceNode:
    def __init__(self, price):
        self.price = price
        self.left = None
        self.right = None


def insert(root, price):
    if root is None:
        return PriceNode(price)
    if price < root.price:
        root.left = insert(root.left, price)
    elif price > root.price:
        root.right = insert(root.right, price)
    return root


def inorder(root, result):
    if root is not None:
        inorder(root.left, result)
        result.append(root.price)
        inorder(root.right, result)


def find_min(root):
    if root is None:
        return None
    cur = root
    while cur.left is not None:
        cur = cur.left
    return cur.price


def find_max(root):
    if root is None:
        return None
    cur = root
    while cur.right is not None:
        cur = cur.right
    return cur.price


def search(root, target):
    cur = root
    while cur is not None:
        if target == cur.price:
            return True
        elif target < cur.price:
            cur = cur.left
        else:
            cur = cur.right
    return False


def count_in_range(root, low, high):
    if root is None:
        return 0
    if root.price < low:
        return count_in_range(root.right, low, high)
    if root.price > high:
        return count_in_range(root.left, low, high)
    return 1 + count_in_range(root.left, low, high) + count_in_range(root.right, low, high)


def delete_node(root, price):
    if root is None:
        return None
    if price < root.price:
        root.left = delete_node(root.left, price)
    elif price > root.price:
        root.right = delete_node(root.right, price)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        # Node with two children: replace with inorder successor
        successor_val = find_min(root.right)
        root.price = successor_val
        root.right = delete_node(root.right, successor_val)
    return root


def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    root = None

    # Optional initial batch input from user
    initial = input("Enter initial prices separated by spaces (or press Enter to start empty): ").strip()
    if initial:
        for token in initial.split():
            try:
                root = insert(root, float(token))
            except ValueError:
                print(f"Skipped invalid value: '{token}'")

    while True:
        print("\n=== Product Price Analyzer Menu (BST) ===")
        print("1. Insert Price")
        print("2. Display Prices (Ascending / Inorder)")
        print("3. Find Lowest & Highest Price")
        print("4. Search Price")
        print("5. Count Prices in Range [low, high]")
        print("6. Delete Price")
        print("7. Average Price")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            val = get_float("Enter price to insert: ")
            root = insert(root, val)
            print(f"Inserted {val}")

        elif choice == "2":
            prices = []
            inorder(root, prices)
            if not prices:
                print("Tree is empty.")
            else:
                print("Prices (Ascending):", prices)

        elif choice == "3":
            if root is None:
                print("Tree is empty.")
            else:
                print(f"Lowest: {find_min(root)} | Highest: {find_max(root)}")

        elif choice == "4":
            val = get_float("Enter price to search: ")
            print("Found" if search(root, val) else "Not found")

        elif choice == "5":
            low = get_float("Enter lower bound: ")
            high = get_float("Enter upper bound: ")
            if low > high:
                low, high = high, low
            print(f"Count in [{low}, {high}]: {count_in_range(root, low, high)}")

        elif choice == "6":
            val = get_float("Enter price to delete: ")
            if search(root, val):
                root = delete_node(root, val)
                print(f"Deleted {val}")
            else:
                print(f"Price {val} not found in tree.")

        elif choice == "7":
            prices = []
            inorder(root, prices)
            if not prices:
                print("Tree is empty. Average cannot be calculated.")
            else:
                avg = sum(prices) / len(prices)
                print(f"Average Price: {avg:.2f}")

        elif choice == "8":
            print("Exiting Product Price Analyzer.")
            break

        else:
            print("Invalid choice. Please select 1 to 8.")
