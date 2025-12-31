def sort_and_find_median(numbers):
    sort(numbers)  # Custom selection sort
    n = len(numbers)

    if n % 2 == 0:
        # If even number of elements, return average of middle two
        mid1 = numbers[n // 2 - 1]
        mid2 = numbers[n // 2]
        return (mid1 + mid2) / 2
    else:
        # If odd, return the middle element
        return numbers[n // 2]


def sort(numbers):
    # Selection sort implementation
    n = len(numbers)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if numbers[j] < numbers[min_index]:
                min_index = j
        # Swap
        numbers[i], numbers[min_index] = numbers[min_index], numbers[i]


def main():
    # Simple user interface
    input_str = input("Enter numbers separated by spaces: ")
    numbers = list(map(int, input_str.strip().split()))

    median = sort_and_find_median(numbers)
    print("The median is:", median)


if __name__ == "__main__":
    main()
