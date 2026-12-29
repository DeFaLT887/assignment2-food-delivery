# Task 8: Handle division by zero

def calculate_average(total, count):
    """Calculate average order value safely, returning None when count is zero."""
    try:
        average = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return average


print("=== Testing with positive count ===")
avg_positive = calculate_average(52800, 8)
if avg_positive is not None:
    print(f"Average order value: {avg_positive:.2f} KZT")

print("\n=== Testing with zero count ===")
avg_zero = calculate_average(0, 0)
print(f"Returned value: {avg_zero}")
