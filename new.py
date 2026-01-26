# 1. The Decorator (The Wrapper Factory)
def my_logger(func):
    # 2. The Wrapper (The Actual Middleware)
    def wrapper():
        print("LOG: Start Request")
        print("LOG: End Request")
        func() # Run the original function
    return wrapper

# 3. Applying it
@my_logger
def process_payment():
    print("Processing $10...")

# 4. Usage
process_payment()