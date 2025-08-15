print("Simple Calculator")

num1 = float(input("Enter the first number: \n"))
num2 = float(input("Enter the second number: \n"))
operator = input("Enter an operator: \n")

result={
    "+":num1 + num2,
    "-":num1 - num2,
    "*":num1 * num2,
    "/":num1 / num2
}.get(operator,"Invalid operator!!!")

print("Result: \n",result)
