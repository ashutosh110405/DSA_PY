"""
Trial Question 4: Binary Search Tree - Employee Salary Analysis (50 Marks)
--------------------------------------------------------------------------
Insert employee salaries: 55000, 42000, 75000, 30000, 48000, 62000, 90000, 25000, 82000, 68000
into a Binary Search Tree (BST) and perform the required operations:
1. Display all salaries in ascending order (inorder traversal).
2. Find the highest and lowest salary (handle empty tree boundary).
3. Search for a specific salary.
4. Count how many employees earn within a given range [low, high] inclusive.
5. Delete a salary (e.g., 75000, a node with two children) using inorder successor.
6. Calculate the average salary after deletion.
"""


# Node class representing a node in the Binary Search Tree
class BSTNode:
    def __init__(self, salary):
        self.salary = salary      # Key stored in the node
        self.left = None          # Left child (salaries < self.salary)
        self.right = None         # Right child (salaries > self.salary)


# Insert a salary into the BST recursively
def insert(root, salary):
    if root is None:              # Base case: empty spot found
        return BSTNode(salary)
    if salary < root.salary:      # Go to left subtree for smaller values
        root.left = insert(root.left, salary)
    elif salary > root.salary:    # Go to right subtree for larger values
        root.right = insert(root.right, salary)
    # Duplicate salaries are ignored to keep BST keys unique
    return root


# Inorder traversal (Left -> Root -> Right) returns salaries in ascending order
def inorder(root, result):
    if root is not None:
        inorder(root.left, result)
        result.append(root.salary)
        inorder(root.right, result)
    return result


# Find the minimum salary node (leftmost node in the BST)
def find_min(root):
    if root is None:              # Boundary case: empty tree
        return None
    while root.left is not None:
        root = root.left
    return root


# Find the maximum salary node (rightmost node in the BST)
def find_max(root):
    if root is None:              # Boundary case: empty tree
        return None
    while root.right is not None:
        root = root.right
    return root


# Iterative search for a salary in the BST (O(h) time, where h is tree height)
def search(root, target):
    while root is not None:
        if target == root.salary:
            return True
        # Move left if target is smaller, right if larger
        root = root.left if target < root.salary else root.right
    return False


# Count salaries within [low, high] inclusive using BST pruning
def count_in_range(root, low, high):
    if root is None:              # Base case: empty subtree
        return 0
    if root.salary < low:         # Current node & entire left subtree are < low; skip left
        return count_in_range(root.right, low, high)
    if root.salary > high:        # Current node & entire right subtree are > high; skip right
        return count_in_range(root.left, low, high)
    # Current node is within [low, high]; count it and check both subtrees
    return 1 + count_in_range(root.left, low, high) + count_in_range(root.right, low, high)


# Delete a salary node from the BST
def delete(root, salary):
    if root is None:              # Boundary case: salary not found / empty tree
        return None
    if salary < root.salary:
        root.left = delete(root.left, salary)
    elif salary > root.salary:
        root.right = delete(root.right, salary)
    else:
        # Case 1 & 2: Node has 0 or 1 child
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        # Case 3: Node has 2 children -> replace with inorder successor (min of right subtree)
        successor = find_min(root.right)
        root.salary = successor.salary
        # Delete the duplicate successor node from the right subtree
        root.right = delete(root.right, successor.salary)
    return root


# Compute (total_sum, node_count) recursively for calculating average salary
def sum_and_count(root):
    if root is None:
        return 0, 0
    left_sum, left_cnt = sum_and_count(root.left)
    right_sum, right_cnt = sum_and_count(root.right)
    return left_sum + right_sum + root.salary, left_cnt + right_cnt + 1


# ---- Demo Execution ----
if __name__ == "__main__":
    root = None
    salaries = [55000, 42000, 75000, 30000, 48000, 62000, 90000, 25000, 82000, 68000]

    for sal in salaries:
        root = insert(root, sal)

    print("Salaries (Ascending):", inorder(root, []))

    min_node = find_min(root)
    max_node = find_max(root)
    print("Lowest salary:", min_node.salary if min_node else "Empty tree")
    print("Highest salary:", max_node.salary if max_node else "Empty tree")

    print("Search 62000:", "Found" if search(root, 62000) else "Not found")
    print("Search 50000:", "Found" if search(root, 50000) else "Not found")

    print("Employees earning between 45000 and 80000:", count_in_range(root, 45000, 80000))

    # Delete 75000 (node with two children: 62000/68000 on left, 90000/82000 on right)
    root = delete(root, 75000)
    print("After deleting 75000:", inorder(root, []))

    # Boundary: attempt to delete a salary that does not exist
    root = delete(root, 99999)

    total, count = sum_and_count(root)
    if count > 0:                 # Boundary check: avoid division by zero on empty tree
        print(f"Average salary: {total}/{count} = {total / count:.2f}")
    else:
        print("Tree is empty. No average to compute.")
