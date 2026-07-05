def insertion_sort_desc(numbers):
    for i in range(1, len(numbers)):
        current = numbers[i]
        j = i - 1

        while j >= 0 and numbers[j] < current:
            numbers[j + 1] = numbers[j]
            j -= 1

        numbers[j + 1] = current


def main():
    n = int(input("Enter the number of elements: "))

    numbers = []

    print("Enter the elements:")
    for i in range(n):
        numbers.append(int(input()))

    insertion_sort_desc(numbers)

    print("\nSorted array in monotonically decreasing order:")
    print(*numbers)


if __name__ == "__main__":
    main()