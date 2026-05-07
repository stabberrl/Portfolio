def calculate_total_price(items):
    """Calculate total price of items."""
    total = 0
    for item in items:
        # Bug: price is retrieved as string but used in math operation
        price = item.get('price', '0')
        total += price
    return total

def print_numbers(n):
    """Print numbers from 1 to n."""
    # Bug: off-by-one - range(1, n) prints 1 to n-1, not 1 to n
    for i in range(1, n):
        print(i)

def process_user(user_data):
    """Process user data."""
    # Bug: no null check - will fail if user_data is None
    name = user_data.get('name')
    return f"Hello, {name}!"

if __name__ == "__main__":
    items = [{'price': 10}, {'price': 20}]
    print(f"Total: {calculate_total_price(items)}")

    print_numbers(5)

    user = None
    print(process_user(user))
