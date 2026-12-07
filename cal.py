def positive_negative_sums(numbers):
	positive_sum = sum(number for number in numbers if number > 0)
	negative_sum = sum(number for number in numbers if number < 0)
	return positive_sum, negative_sum


count = int(input("How many integers will you enter: "))
values = [int(input(f"Enter integer {index + 1}: ")) for index in range(count)]

positive, negative = positive_negative_sums(values)
print("Sum of positive numbers:", positive)
print("Sum of negative numbers:", negative)
