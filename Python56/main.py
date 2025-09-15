# 🐍 Python Medium-Level Questions
# 1. Reverse Words in a String
# Q: Write a Python program to reverse the order of words in a string.
def reverse_words(sentence):
    return " ".join(sentence.split()[::-1])

print(reverse_words("I love Python"))
# Output: Python love I
# 2. Find Second Largest Number in a List
# Q: Find the second largest element in a list.
def second_largest(nums):
    unique = list(set(nums))
    unique.sort()
    return unique[-2]

print(second_largest([10, 20, 4, 45, 99]))
# Output: 45
# 3. Check Anagram
# Q: Check if two strings are anagrams.
def is_anagram(s1, s2):
    return sorted(s1) == sorted(s2)

print(is_anagram("listen", "silent"))
# Output: True 

# 4. Count Vowels in a String
# Q: Count the number of vowels in a string.
def count_vowels(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")

print(count_vowels("Python Programming"))
# Output: 4
# 5. Fibonacci Using Recursion
# Q: Print Fibonacci numbers using recursion.
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print([fibonacci(i) for i in range(7)])
# Output: [0, 1, 1, 2, 3, 5, 8]
# 6. Find Duplicates in a List
# Q: Find all duplicates in a list.
def find_duplicates(nums):
    seen, dupes = set(), set()
    for n in nums:
        if n in seen:
            dupes.add(n)
        else:
            seen.add(n)
    return list(dupes)

print(find_duplicates([1,2,3,2,4,5,1]))
# Output: [1, 2]
# 7. Palindrome Check
# Q: Check if a string is a palindrome.
def is_palindrome(s):
    return s == s[::-1]

print(is_palindrome("madam"))
# Output: True
# 8. Find Missing Number in Range
# Q: Find the missing number in a list of 1 to n.
def missing_number(nums):
    n = len(nums) + 1
    return n*(n+1)//2 - sum(nums)

print(missing_number([1,2,4,5]))
# Output: 3
# 9. Character Frequency Counter
# Q: Count frequency of each character in a string.
from collections import Counter

def char_frequency(s):
    return Counter(s)

print(char_frequency("programming"))
# Output: Counter({'r':2,'g':2,'m':2,'p':1,'o':1,'a':1,'i':1,'n':1})
# 10. Remove Duplicates from List
# Q: Remove duplicates while preserving order.
def remove_duplicates(nums):
    seen, result = set(), []
    for n in nums:
        if n not in seen:
            result.append(n)
            seen.add(n)
    return result

print(remove_duplicates([1,2,2,3,4,4,5]))
# Output: [1,2,3,4,5]
# 11. Matrix Transpose
# Q: Transpose a matrix (2D list).
def transpose(matrix):
    return [[row[i] for row in matrix] for i in range(len(matrix[0]))]

print(transpose([[1,2,3],[4,5,6]]))
# Output: [[1,4],[2,5],[3,6]]
# 12. Factorial Using Recursion
# Q: Find factorial of a number using recursion.
def factorial(n):
    return 1 if n==0 else n * factorial(n-1)

print(factorial(5))
# Output: 120
# 13. Merge Two Sorted Lists
# Q: Merge two sorted lists into one sorted list.
def merge_sorted(a, b):
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            result.append(a[i]); i+=1
        else:
            result.append(b[j]); j+=1
    result.extend(a[i:]); result.extend(b[j:])
    return result

print(merge_sorted([1,3,5],[2,4,6]))
# Output: [1,2,3,4,5,6]
# 14. Find Prime Numbers in Range
# Q: Find all prime numbers in a given range.
def primes_in_range(n):
    primes = []
    for num in range(2, n+1):
        if all(num % i != 0 for i in range(2, int(num**0.5)+1)):
            primes.append(num)
    return primes

print(primes_in_range(20))
# Output: [2,3,5,7,11,13,17,19]
# 15. Flatten a Nested List
# Q: Flatten a nested list.
def flatten(lst):
    result = []
    for i in lst:
        if isinstance(i, list):
            result.extend(flatten(i))
        else:
            result.append(i)
    return result

print(flatten([1,[2,[3,4]],5]))
# Output: [1,2,3,4,5]
