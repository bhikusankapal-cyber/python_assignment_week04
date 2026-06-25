def number_palindrome(num):
    if str (num) == str(num)[::-1]:
        print(num,"is palidrome")
    else:
        print(num,"is not palindrome")

number_palindrome(121)
    