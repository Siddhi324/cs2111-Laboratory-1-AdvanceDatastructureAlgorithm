import random
 
 
# Node Class
class Node:
    def __init__(self, roll_no, name, level):
        self.roll_no = roll_no
        self.name = name
        self.forward = [None] * (level + 1)
 
 
# Skip List Class
class SkipList:
    def __init__(self, max_level=4):
        self.MAX_LEVEL = max_level
        self.current_level = 0
        self.header = Node(-1, "HEADER", self.MAX_LEVEL)
 
    # Generate Random Level
    def random_level(self):
        level = 0
        while random.random() < 0.5 and level < self.MAX_LEVEL:
            level += 1
        return level
 
    # Insert Student
    def insert_student(self, roll_no, name):
        update = [None] * (self.MAX_LEVEL + 1)
        current = self.header
 
        for i in range(self.current_level, -1, -1):
            while (current.forward[i] is not None and
                   current.forward[i].roll_no < roll_no):
                current = current.forward[i]
            update[i] = current
 
        current = current.forward[0]
 
        if current is not None and current.roll_no == roll_no:
            print("Roll number already exists!")
            return
 
        new_level = self.random_level()
 
        if new_level > self.current_level:
            for i in range(self.current_level + 1, new_level + 1):
                update[i] = self.header
            self.current_level = new_level
 
        new_node = Node(roll_no, name, new_level)
 
        for i in range(new_level + 1):
            new_node.forward[i] = update[i].forward[i]
            update[i].forward[i] = new_node
 
        print("Student inserted successfully!")
 
    # Search Student
    def search_student(self, roll_no):
        current = self.header
 
        for i in range(self.current_level, -1, -1):
            while (current.forward[i] is not None and
                   current.forward[i].roll_no < roll_no):
                current = current.forward[i]
 
        current = current.forward[0]
 
        if current is not None and current.roll_no == roll_no:
            print("Student Found!")
            print("Roll Number:", current.roll_no)
            print("Student Name:", current.name)
            return current
        else:
            print("Student not found!")
            return None
 
    # Delete Student
    def delete_student(self, roll_no):
        update = [None] * (self.MAX_LEVEL + 1)
        current = self.header
 
        for i in range(self.current_level, -1, -1):
            while (current.forward[i] is not None and
                   current.forward[i].roll_no < roll_no):
                current = current.forward[i]
            update[i] = current
 
        current = current.forward[0]
 
        if current is not None and current.roll_no == roll_no:
            for i in range(self.current_level + 1):
                if update[i].forward[i] == current:
                    update[i].forward[i] = current.forward[i]
 
            while (self.current_level > 0 and
                   self.header.forward[self.current_level] is None):
                self.current_level -= 1
 
            print("Student deleted successfully!")
        else:
            print("Student not found!")
 
    # Display All Students
    def display_students(self):
        current = self.header.forward[0]
 
        if current is None:
            print("Student database is empty!")
            return
 
        print("\n----- STUDENT DATABASE -----")
        while current is not None:
            print("Roll Number:", current.roll_no,
                  "| Name:", current.name)
            current = current.forward[0]
 
 
# Main Program
def main():
    students = SkipList()
 
    while True:
        print("\n===== STUDENT DATABASE MANAGEMENT =====")
        print("1. Insert Student")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. Display Students")
        print("5. Exit")
 
        choice = input("\nEnter your choice: ")
 
        if choice == "1":
            try:
                roll_no = int(input("Enter Roll Number: "))
            except ValueError:
                print("Invalid roll number! Please enter digits only.")
                continue
            name = input("Enter Student Name: ")
            students.insert_student(roll_no, name)
 
        elif choice == "2":
            try:
                roll_no = int(input("Enter Roll Number to Search: "))
            except ValueError:
                print("Invalid roll number! Please enter digits only.")
                continue
            students.search_student(roll_no)
 
        elif choice == "3":
            try:
                roll_no = int(input("Enter Roll Number to Delete: "))
            except ValueError:
                print("Invalid roll number! Please enter digits only.")
                continue
            students.delete_student(roll_no)
 
        elif choice == "4":
            students.display_students()
 
        elif choice == "5":
            print("Exiting program. Thank you!")
            break
 
        else:
            print("Invalid choice! Please enter a number from 1 to 5.")
 
 
if __name__ == "__main__":
    main()
