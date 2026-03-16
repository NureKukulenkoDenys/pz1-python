#Завдання 1 

# def find_min(a, b, c):
#     min = a
    
#     if b < min:
#         min = b
#     if c < min:
#         min = c
        
#     print(min)

# find_min(5, 2, 8)

#Завдання 2

# def reverse_string(s):
#     reversed_str = ""
#     for char in s:
#         reversed_str = char + reversed_str
#     return reversed_str

# print(reverse_string("hello"))

#Завдання 3

# def is_palindrome(word):
#     left = 0
#     right = len(word) - 1

#     while left < right:
#         if word[left] != word[right]:
#           return  print("not palindrom")
#         left += 1
#         right -= 1

#     print("palindrom") 

# is_palindrome("фвіва")

#Завдання 4

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quicksort(left) + middle + quicksort(right)


numbers = [5, 3, 8, 4, 2, 7, 1, 6]

sorted_numbers = quicksort(numbers)

print("sorted array", sorted_numbers)