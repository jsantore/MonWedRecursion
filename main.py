
def factorial(number):
    if number == 1:
        return 1
    result = number * factorial(number - 1)
    return result

def fibonacci(n):
    if n == 1:
        return 1
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def is_palindrome(text):
    if len(text) == 1 or len(text) == 0:
        return True
    if text[0] != text[-1]:
        return False
    next_text = text[1:-1]
    return is_palindrome(next_text)

# text=input("EnterTest of check")
# answer = is_palindrome(text)
# print("was the text a palindrome:", answer)
number_to_use = int(input("Enter a number: "))
answer = factorial(number_to_use)
print(f"the factorial of {number_to_use} is {answer}")
answer2 = fibonacci(number_to_use)

print(f"the fibonacci of {number_to_use} is {answer2}")