# numbers.py

# 1. Define a function to check if a number is prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# 2. Generate a list of prime numbers from 1 to 100
primes = [num for num in range(1, 101) if is_prime(num)]

# 3. Save the list of primes to a file named primes.txt
with open("primes.txt", "w") as f:
    for prime in primes:
        f.write(str(prime) + "\n")

print("Prime numbers saved to primes.txt")

