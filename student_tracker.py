def add_student(stu, mar):
    a=int(input("number of students:"))
    for i in range(1,a+1):
        print("added student",i)
        b=input("name:")
        stu.append(b)
        b=int(input("marks:"))
        mar.append(b)
def topper(stu, mar):
    if len(mar)==0:
        print("enter a student first")
    else:
        A=max(mar)
        for i in range(len(mar)):
            if A==mar[i]:
                B=i
                break
        print("topper is",stu[B],"with",mar[B],"marks")
def students(stu, mar):
    if len(mar)==0:
        print("enter a student first")
    else:
        for i in range(len(stu)):
            print(str(i+1)+".",stu[i],"with",mar[i])
def ave(mar):
    if len(mar)==0:
        print("enter a student first")
    else:
        a=sum(mar)/len(mar)
        print("average:",a)
student=[]
marks=[]
while True:
    opt=int(input("""-menu-
1. add student
2. show students
3. show topper
4. average
5. exit
=>"""))
    if opt==1:
        add_student(student, marks)
    elif opt==2:
        students(student, marks)
    elif opt==3:
        topper(student, marks)
    elif opt==4:
        ave(marks)
    elif opt==5:
        break