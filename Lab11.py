import matplotlib.pyplot as plt

with open("data/students.txt", "r") as file:
    students=file.readlines()
with open("data/assignments.txt", "r") as file:
    assignments=file.readlines()
with open("data/submissions.txt", "r") as file:

    submissions=file.readlines()
print("1. Student grade")
print("2. Assignment statistics")
print("3. Assignment graph")
choice=input("Enter your selection: ")

if choice=="1":
    name=input("What is the student's name: ")
    if name in data["students"]:
        scores=data["students"][name]
        print(f"{round(sum(scores)/len(scores))}%")
    else:
        print("Student not found.")

elif choice=="2":
    assign=input("What is the assignment name: ")
    if assign in data["assignments"]:
        scores=data["assignments"][assign]
        print(f"Max: {max(scores)}")
        print(f"Min: {min(scores)}")
        print(f"Avg: {sum(scores)/len(scores)}")
    else:
        print("Assignment not found.")

elif choice=="3":
    assign=input("What is the assignment name: ")
    if assign in data["assignments"]:
        scores=data["assignments"][assign]
        plt.hist(scores, bins=[0, 25, 50, 75, 100])
        plt.show()
    else:
        print("Assignment not found.")