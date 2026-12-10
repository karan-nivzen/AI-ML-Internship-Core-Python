def square(n):
    return n * n
def cube(n):
    return n * n * n
def is_even(n):
    return n % 2 == 0
if __name__ == "__main__":
    print("Square:", square(4))
    print("Cube:", cube(3))
    print("Even:", is_even(7))