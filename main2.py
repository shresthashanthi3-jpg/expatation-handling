try:
    num1,num2 = eval(input("Enter two numbers, seprate by a comma : "))

except ZeroDivisionError as ex:
    print("Devision by zero is error !!")

except SyntaxError:
    print("Comma is missing. Enter numbers seprated by comma like this 1,2")

except:
    print("Wrong input")

else:
    print("No exceptions")

finally:
    print("This will execute no matter what")