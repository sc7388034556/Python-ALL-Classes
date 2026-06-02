import json
def addStudent():
    name = input("Enter Student Name: ")
    stu_class = input("Enter Student Class: ")
    stu_address = input("Enter Student Address: ")
    data = {"name":name,"class":stu_class,"address":stu_address}
    # Getting Old Data
    oldData = []
    with open("data.json","r") as file:
        oldData = json.load(file)
    data["id"] = len(oldData) + 1
    oldData.append(data)
    with open("data.json","w") as file:
        json.dump(oldData,file)
    print("-"*5,"Student Added Stuccessfully","-"*5)
   
def updateStudent():
    id = input("Enter ID Of Student: ") # 3
    data = []
    with open("data.json","r") as file:
        data = json.load(file)
    isIDExists = False
    for student in data:
        if str(student["id"]) == id:
            isIDExists = True
            break
    if not isIDExists:
        print("ID Not Found")
        return
    print("Enter Blank Space If you don't want to change value")
    new_name = input("Enter New Name: ") # Student 4
    new_class = input("Enter New Class: ") #
    new_address = input("Enter New Address: ") #
    for i in range(len(data)):
        user = data[i]
        if(str(user["id"]) == id):
            if new_name != "":
                user["name"] = new_name
            if new_class != "":
                user["class"] = new_class
            if new_address != "":
                user["address"] = new_address
    with open("data.json","w") as file:
        json.dump(data,file)
    print("="*5,"Student Updated Successfully","="*5)
    
def searchStudent():
    id = input("Enter Student ID: ")
    data = []
    with open("data.json","r") as file:
        data = json.load(file)
    for student in data:
        if str(student["id"]) == id:
            print(student)
            return
    print("Student Not Found")

def deleteStudent():
    id = input("Enter Student ID: ")
    data = []
    with open("data.json","r") as file:
        data = json.load(file)
    updatedData = []
    isFound = False
    for student in data:
        if str(student["id"]) != id:
            updatedData.append(student)
        else:
            isFound = True
    with open("data.json","w") as file:
        json.dump(updatedData,file)
    if isFound:
        print("Student Deleted Successfully")
    else:
        print("Student Not Found")

def showAll():
    data = []
    with open("data.json","r") as file:
        data = json.load(file)
    print(data)

print("-"*40)
print("Welcome To Student Management System")
print("-"*40)
while True:
    print("Choose Operation\n1.Add Student\n2.Update Student\n3.Search Student\n4.Delete Student\n5. Show All Students\n6. Close")
    choice = input("Enter Choice: ")
    if choice == "1":
        addStudent()
    elif choice == "2":
        updateStudent()
    elif choice == "3":
        searchStudent()
    elif choice == "4":
        deleteStudent()
    elif choice == "5":
        showAll()
    elif choice == "6":
        break
    print("-"*40)
    