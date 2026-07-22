# num = 6
# if num > 0:
#     print("Positive")

# num = int(input("enter any number"))
# if num > 0:
#     print("Positive")
# else:
#     print("negative")

# elif statement
# marks = 85
# if marks>=80:
#     print("congrats you have achieved distinction")

# elif marks>=70:
#     print("Congratulations you have achieved first division")

# elif marks >=60:
#     print("Congratulations you have achieved second division")

# nested if

# age = 20
# has_licensed = True 
# if age > 20:
#     if has_licensed:
#         print("you can drive")
#     else:
#         print("you nedd a license to drive")
# else:
#     print("you are not eligible for drive")

# num = int(input("enter a number:"))


# if num%2==0:
#     print("even")
# else:
#     print("odd")

# num = int(input("Choose a number:"))

# if num==1:
#     print("Sunday")
# elif num==2:
#     print("Monday")
# elif num==3:
#     print("Tuesday")
# elif num==4:
#     print("Wednesday")
# elif num==5:
#     print("Thursday")
# elif num==6:
#     print("Friday")
# elif num==7:
#     print("Saturday")
# else:
#     print("Invalid")


num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))
operator = input("enter any operator(+, -, *, /): ")


if operator == "+":
    print("Result =", num1 + num2)
if operator == "-":
    print("Result =", num1 - num2)
if operator == "*":
    print("Result =", num1 * num2)
if operator == "/":
    print("Result =", num1 / num2)

