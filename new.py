try:
    result = e
except ZeroDivisionError:
    # Catches ONLY division by zero
    print("You cannot divide by zero.")
except Exception as e:
    # Catches ALL other errors (like 'catch (e)')
    print(f"Unknowns error: {e}")