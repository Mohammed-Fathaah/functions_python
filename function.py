#1)factorial of a number.
# def factorial(n):
#     result=1
#     for i in range(1,n+1):
#         result*=i
#     return result
# print(factorial(5))

#2)prime or not
# def is_prime(n):
#     if n<=1:
#         return False
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True
# print(is_prime(7))
# print(is_prime(10))

#3)sum of lists
# def list_sum(numbers):
#     total=0
#     for n in numbers:
#         total+=n
#     return total
# print(list_sum([1,2,3,4,5]))

#5)reverse a string
# def reverse_string(s):
#     return s[::-1]
# print(reverse_string("python"))

#6)count vowels in astring
# def count_vowels(s):
#     vowels="aeiouAEIOU"
#     count=0
#     for ch in s:
#         if ch in vowels:
#             count+=1
#     return count
# print(count_vowels("malayalam"))

#7)check palindrome
# def is_palindrome(s):
#     return s==s[::-1]
# print(is_palindrome("malayalam"))

#10)unique elements from list
# def unique_list(lst):
#     unique=[]
#     for item in lst:
#         if item not in unique:
#             unique.append(item)
#     return unique
# print(unique_list([1,2,2,3,4,5,5]))