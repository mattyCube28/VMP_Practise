def output_min(a, b, c):
    if a <= b and a <=c:
        smallest = a
    elif b <= a and b <= c:
        smallest = b
    else:
        smallest = c
    print(f"Найменше значення: {smallest}") 

def reversed_string(text):
    reversed_text = " "
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text

def palindrome(text):
    text_to_lower = text.replace("", "").lower()
    if text_to_lower == text_to_lower[::-1]:
        return True
    else:
        return False

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

def main():
    output_min(10, 5, 8)
    print(reversed_string("hello"))
    word = "радар"
    if palindrome(word):
        print(f'"{word}" - це паліндром')
    else:
        print(f'{word}" - не є паліндромом')
    unsorted_array = [33, 15, 89, 5, 77, 15, 22, 9, 100, 42]
    sorted_array = quicksort(unsorted_array)
    print(f"Початковий масив: {unsorted_array}")
    print(f"Відсортований масив: {sorted_array}")
main()