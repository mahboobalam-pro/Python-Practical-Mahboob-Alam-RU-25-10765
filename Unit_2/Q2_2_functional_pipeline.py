# Name: Mahboob Alam
# Roll Number: RU-25-10765
# Unit: 2
# Question Number: 2.2

operations_executed = 0

def track_operation():
    global operations_executed
    operations_executed += 1

def factorial(n):
    track_operation()
    if n < 0: raise ValueError("Factorial is not defined for negative numbers.")
    return 1 if n <= 1 else n * factorial(n - 1)

def fibonacci(n):
    track_operation()
    if n < 0: raise ValueError("Enter a non-negative position.")
    if n <= 1: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(values):
    track_operation()
    return 0 if not values else values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None: high = len(values) - 1
    track_operation()
    if low > high: return -1
    mid = (low + high) // 2
    if values[mid] == target: return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    track_operation()
    return f"{message}, {name}!"

def add_to_total(value, total=0):
    track_operation()
    return total + value

def main():
    while True:
        print("\n1. Fibonacci  2. Factorial  3. Recursive list sum")
        print("4. Binary search  5. Scope/default/keyword demo  6. Data pipeline  0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                n = int(input("How many Fibonacci terms? "))
                print([fibonacci(i) for i in range(n)])
            elif choice == "2":
                print("Factorial:", factorial(int(input("Enter n: "))))
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Target: "))
                print("Sorted list:", values, "| Index:", recursive_binary_search(values, target))
            elif choice == "5":
                print(greet())
                print(greet(name="Mahboob", message="Hello"))
                print("Default argument example:", add_to_total(5, total=10))
                print("Global operation counter:", operations_executed)
            elif choice == "6":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                cleaned = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, cleaned))
                transformed = list(map(lambda x: round((x * 0.90) ** 2, 2), evens))
                print("Cleaned non-negative values:", cleaned)
                print("Even values:", evens)
                print("Discounted then squared values:", transformed)
                track_operation()
            elif choice == "0":
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Input error:", error)
    print("Total operations executed:", operations_executed)

if __name__ == "__main__":
    main()
