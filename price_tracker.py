"""
Price Tracker Script
Tracks product prices and alerts when they drop to or below a target price.
"""

import requests
from bs4 import BeautifulSoup
import re

def get_price_from_page(url):
    """
    Fetches the webpage and attempts to extract the price.
    Returns the price as a float, or None if not found.
    """
    try:
        # Set a user-agent to avoid being blocked by some sites
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

        # Fetch the webpage
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raises HTTPError for 4xx or 5xx responses

        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')

        # Look for price in common HTML patterns
        price_patterns = [
            {'class': re.compile(r'price', re.I)},
            {'class': re.compile(r'cost', re.I)},
            {'class': re.compile(r'amount', re.I)},
            {'itemprop': 'price'},
            {'property': 'og:price:amount'},
        ]

        for pattern in price_patterns:
            price_element = soup.find(attrs=pattern)
            if price_element:
                price_text = price_element.get_text()
                # Extract numeric value from text
                price_match = re.search(r'[\d,]+\.?\d*', price_text.replace(',', ''))
                if price_match:
                    return float(price_match.group())

        # Fallback: search for dollar sign followed by numbers in text
        text = soup.get_text()
        price_matches = re.findall(r'\$[\d,]+\.?\d*', text)
        if price_matches:
            price_text = price_matches[0].replace('$', '').replace(',', '')
            return float(price_text)

        return None

    except requests.exceptions.InvalidURL:
        print("Error: Invalid URL format.")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"Error: Page not found or inaccessible - {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Error: Failed to fetch the page - {e}")
        return None
    except Exception as e:
        print(f"Error: An unexpected error occurred - {e}")
        return None

def main():
    """
    Main function that handles user input and price comparison.
    """
    # Get URL from user
    url = input("Enter the product URL: ").strip()
    if not url:
        print("Error: URL cannot be empty.")
        return

    # Get target price from user
    try:
        target_price = float(input("Enter the target price: $").strip())
    except ValueError:
        print("Error: Please enter a valid number for the target price.")
        return

    # Fetch and parse the current price
    print("\nFetching current price...")
    current_price = get_price_from_page(url)

    if current_price is None:
        print("Could not detect the price on the page.")
        return

    print(f"Current price: ${current_price:.2f}")
    print(f"Target price: ${target_price:.2f}")

    # Check if price is at or below target
    if current_price <= target_price:
        print("\n*** ALERT: Price is at or below your target! ***")
    else:
        print("\nThe price is still above your target.")

if __name__ == "__main__":
    main()
