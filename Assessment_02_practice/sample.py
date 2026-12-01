# Define a Node class to represent each student in the singly linked list
class Node:
    # Constructor to initialize a student node with roll number, name, and marks
    def __init__(self, roll, name, marks):
        self.roll = roll    # Store the student's roll number
        self.name = name    # Store the student's name
        self.marks = marks  # Store the student's marks
        self.next = None    # Pointer to the next node in the list (initially None)


# Define the StudentList class to manage the singly linked list of students
class StudentList:
    # Constructor to initialize an empty linked list
    def __init__(self):
        self.head = None    # Head points to the first node; None means the list is empty

    # Method to add a new student at the end of the linked list
    def add(self, roll, name, marks):
        new = Node(roll, name, marks)   # Create a new Node with the given student details
        if self.head is None:           # If the list is empty
            self.head = new             # Make the new node the head (first node)
        else:
            temp = self.head            # Start traversal from the head node
            while temp.next:            # Move forward until reaching the last node (where next is None)
                temp = temp.next
            temp.next = new             # Link the last node's next pointer to the new node
        print("Student added")          # Confirm that the student was added

    # Method to display all student records in the linked list
    def display(self):
        temp = self.head                # Start traversal from the head node
        if temp is None:                # Check if the list is empty
            print("List is empty")
        while temp:                     # Loop through each node until temp becomes None
            print(temp.roll, temp.name, temp.marks)  # Print current student's details
            temp = temp.next            # Move to the next node

    # Method to search for a student by their roll number
    def search(self, roll):
        temp = self.head                # Start traversal from the head node
        while temp:                     # Loop through the list
            if temp.roll == roll:       # Check if the current node's roll matches the target
                print("Found:", temp.name, temp.marks)  # Print the found student's name and marks
                return                  # Exit the method early since the student was found
            temp = temp.next            # Move to the next node
        print("Student not found")      # Printed only if the loop finishes without finding a match

    # Method to update a student's marks given their roll number
    def update(self, roll, marks):
        temp = self.head                # Start traversal from the head node
        while temp:                     # Loop through the list
            if temp.roll == roll:       # Check if the current node's roll matches
                temp.marks = marks      # Update the student's marks with the new value
                print("Marks updated")  # Confirm the update
                return                  # Exit the method early
            temp = temp.next            # Move to the next node
        print("Student not found")      # Printed if no student with that roll number exists

    # Method to delete a student record by their roll number
    def delete(self, roll):
        temp = self.head                # Start traversal from the head node
        prev = None                     # Keep track of the previous node (None for head)
        while temp:                     # Loop through the list
            if temp.roll == roll:       # Check if the current node is the one to delete
                if prev is None:        # Case 1: The node to delete is the head node
                    self.head = temp.next   # Move head to the second node
                else:                   # Case 2: The node to delete is in the middle or at the end
                    prev.next = temp.next   # Bypass the current node by linking prev to temp.next
                print("Student deleted")    # Confirm deletion
                return                  # Exit the method early
            prev = temp                 # Update prev to current node before moving forward
            temp = temp.next            # Move to the next node
        print("Student not found")      # Printed if the roll number was not found in the list


# --- Driver / Main Program ---

# Create an instance of StudentList
s = StudentList()

# Ask the user how many students they want to add
n = int(input("Enter number of students: "))
for i in range(n):
    r = int(input("Roll number: "))     # Read roll number as an integer
    name = input("Name: ")              # Read name as a string
    m = float(input("Marks: "))         # Read marks as a float
    s.add(r, name, m)                   # Add the student to the linked list

# Display all entered student records
print("\nStudent Records:")
s.display()

# Search for a student by roll number
r = int(input("\nEnter roll number to search: "))
s.search(r)

# Update a student's marks by roll number
r = int(input("Enter roll number to update: "))
m = float(input("Enter new marks: "))
s.update(r, m)

# Delete a student record by roll number
r = int(input("Enter roll number to delete: "))
s.delete(r)

# Display the remaining student records after all operations
print("\nFinal Student List:")
s.display()
