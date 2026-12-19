#Name : NAVEEN KUMAR, ERP ID: RU-25-10872, UNIT 2, Q.No. 2.2

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)


def list_sum(a):
    if len(a) == 0:
        return 0
    return a[0] + list_sum(a[1:])


def binary_search(a, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if a[mid] == key:
        return mid
    elif key < a[mid]:
        return binary_search(a, key, low, mid-1)
    else:
        return binary_search(a, key, mid+1, high)


# Default and Keyword Arguments
def student(name, age=18):
    print("Name:", name)
    print("Age:", age)


# Local and Global Variables
x = 100

def scope():
    x = 50
    print("Local Variable:", x)


while True:
    print("\n===== MENU =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Variables")
    print("7. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        n = int(input("Enter number: "))

        for i in range(n):
            print(fibonacci(i), end=" ")
        print()

    elif ch == "2":
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif ch == "3":
        a = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(a))

    elif ch == "4":
        a = sorted(list(map(int, input("Enter numbers: ").split())))
        key = int(input("Enter search element: "))

        result = binary_search(a, key, 0, len(a)-1)

        if result == -1:
            print("Element Not Found!")
        else:
            print("Element Found at Index:", result)

    elif ch == "5":
        student("Naveen")
        student(age=20, name="Rahul")

    elif ch == "6":
        scope()
        print("Global Variable:", x)

    elif ch == "7":
        print("Program Ended!")
        break

    else:
        print("Invalid Choice!")
