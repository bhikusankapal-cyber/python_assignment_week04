def armstrong(num):
    order = len(str(num))
    total = sum(int(digit) **order for digit in str (num))

    if total == num:
        print(num,"is armstrong number")
    else:
        print(num,"is not a armstrong number")

armstrong(153)
armstrong(370)
armstrong(123)

