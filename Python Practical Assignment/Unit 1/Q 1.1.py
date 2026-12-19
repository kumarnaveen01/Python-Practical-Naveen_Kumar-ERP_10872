#Name : NAVEEN KUMAR, ERP ID: RU-25-10872, UNIT 1, Q.No. 1.1

while True:
    print("\n===== MENU =====")
    print("1. Prime Factors & Prime Check")
    print("2. Armstrong & Palindrome")
    print("3. GCD & LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    try:
        ch = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if ch == 1:
        n = int(input("Enter a number: "))

        if n <= 1:
            print("Not a prime number")
        else:
            factors = []
            for i in range(2, n + 1):
                while n % i == 0:
                    factors.append(i)
                    n //= i

            print("Prime factors:", factors)
            if len(factors) == 1:
                print("Prime Number")
            else:
                print("Not a Prime Number")

    elif ch == 2:
        n = int(input("Enter a number: "))
        temp = n
        rev = 0
        total = 0
        digits = len(str(n))

        while temp > 0:
            d = temp % 10
            rev = rev * 10 + d
            total += d ** digits
            temp //= 10

        if total == n:
            print("Armstrong Number")
        else:
            print("Not Armstrong")

        if rev == n:
            print("Palindrome Number")
        else:
            print("Not Palindrome")

    elif ch == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = a, b

        while b != 0:
            a, b = b, a % b

        gcd = abs(a)
        lcm = abs(x * y) // gcd if gcd != 0 else 0

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif ch == 4:
        rows = int(input("Enter rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == 5:
        pass

    elif ch == 6:
        print("Program Exited!")
        break

    else:
        print("Invalid choice!")
        continue
