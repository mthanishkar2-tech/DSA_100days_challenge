numbers = [4, 7, 2, 7, 5]
unique_numbers = set(numbers)
largest = max(unique_numbers)
unique_numbers.remove(largest)
second_largest = max(unique_numbers)
print(f"The second largest value in the list is: {second_largest}")
