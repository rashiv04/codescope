# Sum of Fibonacci series up to n terms

n = int(input("Enter number of terms: "))

a, b = 0, 1
sum_fibo = 0

for i in range(n):
    print(a, end=" ")
    sum_fibo += a
    a, b = b, a + b

print("\nSum of Fibonacci series:", sum_fibo)