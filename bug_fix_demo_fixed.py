def calculate_total_price(items):
    """Calculate total price of items."""
    total = 0
    for item in items:
        # FIX: Wrong type bug
        # Bug: price is retrieved as string but used in math operation
        # Why it caused a problem: total is an int, and trying to add a string
        #   to an int raises TypeError: unsupported operand type(s)
        # Fix: convert price to int before the math operation
        price = item.get('price', 0)
        total += int(price)
    return total

def print_numbers(n):
    """Print numbers from 1 to n."""
    # FIX: Off-by-one error
    # Bug: range(1, n) prints 1 to n-1, not 1 to n
    # Why it caused a problem: range(1, n) excludes the upper bound,
    #   so calling print_numbers(5) would only print 1,2,3,4 instead of 1-5
    # Fix: use range(1, n+1) to include n in the output
    for i in range(1, n + 1):
        print(i)

def process_user(user_data):
    """Process user data."""
    # FIX: Missing null check
    # Bug: no null check - will fail if user_data is None
    # Why it caused a problem: calling .get() on None raises
    #   AttributeError: 'NoneType' object has no attribute 'get'
    # Fix: add a check for None before accessing the dictionary
    if user_data is None:
        return "Hello, Guest!"
    name = user_data.get('name')
    return f"Hello, {name}!"

if __name__ == "__main__":
    items = [{'price': 10}, {'price': 20}]
    print(f"Total: {calculate_total_price(items)}")

    print_numbers(5)

    user = None
    print(process_user(user))
