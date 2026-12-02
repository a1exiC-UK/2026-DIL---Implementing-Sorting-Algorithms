# Import sleep module to add delay for better visualization of the sorting process

from time import sleep

# Set of numbers to be sorted

numbers = numbers = [63, 8, 100, 21, 74, 2, 45, 86, 13, 34]

# Numbers that have been sorted prior to check if the sorting algorithm is working correctly

sortedNumbers = [2, 8, 13, 21, 34, 45, 63, 74, 86, 100]

# Bubble Sort Algorithm

def bubbleSort(numbers):
    n = len(numbers)
    for i in range(n):
        for j in range(0, n - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                print(numbers)
                sleep(0.1)
    return numbers

# Comparing the sorted numbers with the expected sorted list

if bubbleSort(numbers) == sortedNumbers:
    print("\nThe bubble sort algorithm is working correctly.")
else:
    print("\nThe bubble sort algorithm is not working correctly.")