def add():
    print("hello")
    
print("Calculator\n")
print("1. Addition\n")
print("2. Subtraction\n")
print("3. Multiplication\n")
print("4. Division\n")
opp = int(input("Enter and option from above[1,2,3,4]: "))
print(opp)
match(opp):
    case 1:
        print("Add")
        add()
    case 2:
        print("Sub")
    case 3:
        print("Mul")
    case 4:
        print("Div")
