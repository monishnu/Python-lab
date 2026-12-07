def factorial(number):
	result = 1
	for value in range(2, number + 1):
		result *= value
	return result


number = int(input("Enter a positive integer: "))
if number <= 0:
	print("Please enter a positive integer.")
else:
	print(f"Factorial of {number} is {factorial(number)}")
