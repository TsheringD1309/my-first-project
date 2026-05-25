"""def pattern():#0.5
    for i in range(5):#1
        for j in range(i+1):#1.5
            print("*",end=" ")#1
        print()#0.5
pattern()#0.5"""

students = []---0.5

# Accept 5 student names
for i in range(5):#1.5
    name = input("Enter student name: ")
    students.append(name)

# Display all student names
print("\nStudent Names:")
for name in students:#1.5
    print(name)

# Search for a student name
search_name = input("\nEnter name to search: ")
#1
if search_name in students:#1.5
    print("Found")
else:#0.5
    print("Not Found")#0.5
