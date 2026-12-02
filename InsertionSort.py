# Import sleep module to add delay for better visualization of the sorting process

from time import sleep

# Set of numbers to be sorted

numbers = numbers = [63, 8, 100, 21, 74, 2, 45, 86, 13, 34]

# Numbers that have been sorted prior to check if the sorting algorithm is working correctly

sortedNumbers = [2, 8, 13, 21, 34, 45, 63, 74, 86, 100]

# Insertion Sort Algorithm

def insertionSort(numbers):
    for x in range(0, len(numbers)):
        current = numbers[x]
        indicator = x - 1
        while indicator >= 0 and numbers[indicator] > current:
            numbers[indicator + 1] = numbers[indicator]
            indicator -= 1
        numbers[indicator + 1] = current
        print(numbers)
        sleep(0.1)
    return numbers

# Check the returned numbers matches the expected sorted list

if insertionSort(numbers) == sortedNumbers:
    print("\nThe insertion sort algorithm is working correctly.")
else:
    print("\nThere is an error in the insertion sort algorithm.")