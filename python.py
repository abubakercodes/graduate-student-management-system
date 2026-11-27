import csv
import os
File_Name="graduate_student.csv"
class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show_person_info(self):
        print("Name:",self.name)
        print("Age:",self.age)
class Student(Person):
    def __init__(self,name,age,roll_no,department):
        super().__init__(name,age)
        self.roll_no=roll_no
        self.department=department
    def show_student_info(self):
        super().show_person_info()  
        print("Roll no:",self.roll_no)
        print("Department:",self.department)
class Graduate_student(Student):
    def __init__(self,name,age,roll_no,department,thesis_title,research_area):
        super().__init__(name,age,roll_no,department)
        self.thesis_title=thesis_title
        self.research_area=research_area
    def Display_info(self):
        print("\n"+"="*50)
        print("GRADUATE STUDENT INFO")
        print("="*50)
        self.show_student_info()
        print("Student Thesis Title:",self.thesis_title)
        print("Student Research Area:",self.research_area)
        print("="*50)
    def save_to_file(self):
        file_exists=os.path.exists(File_Name)
        with open(File_Name,'a',newline='') as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["Name","Age","Roll no","Department","Thesis","Reasearch"])
            writer.writerow([self.name,self.age,self.roll_no,self.department,self.thesis_title,self.research_area])
        print("\nData is save to excel file successfully")
def Add_Student():
    print("---Add new graduate stident---")
    name=str(input("Student Name:"))
    age=int(input("Enter Student Age:"))
    roll_no=input("Enter Student Roll no:")
    department=input("Enter Student Department:")
    thesis_title=input("Enter Thesis Tiltle:")
    research_area=input("Enter Reasearch Area:")
    s1=Graduate_student(name,age,roll_no,department,thesis_title,research_area)
    s1.Display_info()
    s1.save_to_file()
def View_All_Student():
    print("---All graduate student---")
    if not os.path.exists(File_Name):
        print("No data found.Add student first.")
        return
    with open(File_Name,'r') as file:
        reader = list(csv.reader(file))
        if len(reader) <= 1:
            print("No data found.")
            return
        for row in reader[1:]:
            print(f"{row[0]} | Age: {row[1]} | Roll: {row[2]} | Dept: {row[3]} | Thesis: {row[4]} | Research: {row[5]}")
            print("-"* 70)
def Search_Student():
    print("---Search student---")
    search_roll = input("Enter student roll no: ")
    found = False
    if not os.path.exists(File_Name):
        print("No data found.")
        return
    with open(File_Name,'r') as file:
        reader = list(csv.reader(file))
        for row in reader[1:]:
            if row[2].lower() == search_roll.lower():
                print("\nStudent found.")
                print(f"Name: {row[0]} | Age: {row[1]} | Roll no: {row[2]} | Departure: {row[3]}")
                print(f"Thesis: {row[4]} | Research: {row[5]}")
                found = True
                break
    if not found:
        print("No student found of this roll no.")
def Delete_Student():
    print("---Delete student---")
    delete_roll = input("Enter roll no you want to delete: ")
    if not os.path.exists(File_Name):
        print("No data found.")
        return
    with open(File_Name,'r') as file:
        rows = list(csv.reader(file))
    new_rows = [rows[0]]
    deleted = False
    for row in rows[1:]:
        if row[2].lower() != delete_roll.lower():
            new_rows.append(row)
        else:
            deleted = True
    with open(File_Name,'w',newline='') as file:
        writer = csv.writer(file)
        writer.writerows(new_rows)
    if deleted:
        print("student deleted successfully.")
    else:
        print("No student found.")
while True:
    print("=================")
    print("Graduate student system")
    print("=================")
    print("1.Add student")
    print("2.View all student")
    print("3.Search student")
    print("4.Delete student")
    print("5.Exit")
    choice = input("Choose option: ")
    if choice == "1":
        Add_Student()
    elif choice == "2":
        View_All_Student()
    elif choice == "3":
        Search_Student()
    elif choice == "4":
        Delete_Student()
    elif choice == "5":
        print("Good bye! Thanks for coming.")
        break
    else:
        print("Wrong choice.Choose (1-5)")
