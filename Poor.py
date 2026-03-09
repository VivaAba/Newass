students = []
# with open("data.txt", "w") as file:
#     file.write("") 

command = int(input("1.Show Student\n2.Add Student\n3.Update Student\n4.Delete Student\n5.Exit\n"))

if command == 1:
    with open("data.txt", "r") as file:
        info = file.read()
        print(info)

elif command == 2:
    with open("data.txt", "a") as file:
        name = input("Name:")
        age = input("Age:")
        file.write(f"\n{name}, {age}")

elif command == 3:
    upd = input("Print name,that you want to Update:")
    newname = input("NewName:")
    newage = int(input("NewAge:"))
    with open("data.txt", "r") as file:
        lines = file.readlines()

        print(lines)
        for line in lines:
            name,age = line.strip().split(",")
            print(name)
            if name ==  upd:
                students.extend([newname, newage])
        #     else:
        #         students.append(i)
        # print(Newinfo)
        # print(students)