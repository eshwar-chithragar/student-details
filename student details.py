regno=int(input("enter the register number:"))
sname=input("enter the student name:")
coursename=input("enter the course name:")
fees=int(input("enter the course fees:"))
income=int(input("enter the family income:"))
kan=int(input("enter the marks of kannada:"))
hin=int(input("enter the marks of hindi:"))
eng=int(input("enter the marks of english:"))
mat=int(input("enter the marks of maths:"))
soc=int(input("enter the marks of social:"))
sci=int(input("enter the marks of science:"))
print("register number:",regno)
print("student name:",sname)
print("course name:",coursename)
print("course fees:",fees)
print("family income:",income)
print("kannada marks:",kan)
print("hindi marks:",hin)
print("english marks:",eng)
print("maths marks:",mat)
print("social marks:",soc)
print("science marks:",sci)
total=kan+hin+eng+mat+soc+sci
print("the total marks:",total)
avg=total/6
print("the average marks:",avg)
if(kan <35 or hin <35 or eng <35 or mat <35 or soc <35 or sci <35):
    print("result is fail")
elif(avg<50):
    print("result is pass")
elif(avg<60):
    print("result is second class")
elif(avg<80):
    print("result is first class")
else:
    print("result is distinction")
    
          
   
    
    
    

 
