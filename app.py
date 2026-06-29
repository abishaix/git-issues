def greet(name):
    return f"Hello, {name}!"


def farewell(name):
    return f"Goodbye, {name}! Keep practicing git."


def add_numbers(a, b):
    return a + b


if __name__ == "__main__":
    print(greet("Abishai - thats me"))
    print("Git practice — commit 2")
    print(farewell("Abishai - how are you doing?"))
    print(f"2 + 3 = {add_numbers(2, 3)}")
    port = 9000
    print(f"Running on port {port}")
