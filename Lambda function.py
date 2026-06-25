square = lambda x: x * x
print("square =", square(5))
cube  = lambda x: x ** x
print("cube =", cube(3))
maximum = lambda a, b: a if a > b else b
print("maximum =", maximum(10,20))
even_odd = lambda n: "Even" if n %2 == 0 else "odd"
print(even_odd(8))
c_to_f = lambda c: (c * 9/5) + 32
print("fahrenheit =", c_to_f(30))
