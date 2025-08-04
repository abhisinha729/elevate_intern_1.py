#CALCULATOR
def add(x,y):
    return x+y
def sub(x,y):
    return x-y
def multi(x,y):
    return (x*y)
def div(x,y):
    if y!=0:
        return (x/y)
    else:
        return("Invalid input")


while True:
    print("\nenter the choice")    
    print("1.Add")
    print("2.Substract")
    print("3.Multiply")
    print("4.Divide")

    choice=input("Enter the choice(1/2/3/4):")
    num_1=float(input("Enter the first number:"))
    num_2=float(input("Enter the second number:"))
    
    
    if choice=="1":
        print(num_1, "+", num_2 ,"=",add(num_1,num_2))
    elif choice=="2":
        print(num_1,"+",num_2,"=",sub(num_1,num_2))  
    elif choice=="3":
        print(num_1,"*",num_2,"=",multi(num_1,num_2))    
    elif choice=="4":
        print(num_1,"/",num_2,"=",div(num_1,num_2))    
    else:
        print("Invalid choice and try again!!")
    
    
    continue_choice=input("Do you wish to  continue calculation(yes/no):")        
    if continue_choice!="yes":
        print("Exiting program.")
        break