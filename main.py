def print_to_10(n):
  if (n > 10):
    return
  print(n)
  print_to_10(n + 1)


print_to_10(1)
'''Factorial'''


def fac(n):
  if (n == 1 or n == 0):
    return 1
  return n * fac(n - 1)


n = int(input("Enter the number: "))

print("Factorial of", n, "is", fac(n))

