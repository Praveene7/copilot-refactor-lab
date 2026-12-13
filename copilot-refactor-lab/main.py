def bubble_sort(items):
    # This function has been refactored.
    """Sort a sequence in ascending order using bubble sort.

    Args:
        items: An iterable of mutually comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    result = list(items)

    for i in range(len(result) - 1):
        swapped = False

        for j in range(len(result) - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        if not swapped:
            break

    return result


def sum_of_squares(numbers):
    # This function has been simplified.
    """Return the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)
