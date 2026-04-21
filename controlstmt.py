#if else:
num=int(input("enter a number"))
if(num%2==0):
    print(num,"is even")
else:
    print(num,"is odd") 
    
#ifelse ladder:
s1=int(input("enter sub1 mark"))
s2=int(input("enter sub2 mark"))
s3=int(input("enter sub3 mark"))
s4=int(input("enter sub4 mark"))
s5=int(input("enter sub5 mark"))
Total=s1+s2+s3+s4+s5
print("Total of marks is",Total)
percentage=Total/500*100
print("The average of student is",percentage)
if(percentage>=90):
    print("class A with Distinction")
elif(percentage<=80 and percentage>=70):
    print("class B")
elif(percentage<=70 and percentage>=60):
    print("class C")
elif(percentage<=60 and percentage>=50):
    print("class D")
else:
    print("Fail")        
            
   
#switch(match)case:
day= int(input("enter a day (1-7)"))
match day:
    case 1:
        print("Sunday")
    case 2:
        print("Monday")
    case 3:
        print("Tuesday")
    case 4:
        print("Wednesday")    
    case 5:
        print("Thursday")
    case 6:
        print("Friday")
    case 7:
        print("Saturday")
    case 8:
        print("Invalid Day")
                        

        
