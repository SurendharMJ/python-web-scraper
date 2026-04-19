"""
Web Scraper: Books to Scrape
Author: Surendhar Jagannathan
Purpose: Scrape book data from a demo website and save to CSV
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# ==========================================
# STEP 1: Send request to website
# ==========================================

print("=" * 50)
print("BOOK SCRAPER STARTED")
print("=" * 50)

# URL of the website we want to scrape
base_url = "https://books.toscrape.com/"
url = "https://books.toscrape.com/"

print(f"\n[1] Fetching website: {url}")

# Send a request to the website
response = requests.get(url)

# Check if request was successful (status code 200)
if response.status_code == 200:
    print("    ✓ Website reached successfully")
else:
    print(f"    ✗ Failed to reach website. Status code: {response.status_code}")
    exit()

# ==========================================
# STEP 2: Parse HTML content
# ==========================================

print("\n[2] Parsing HTML content...")

# Parse the HTML content using BeautifulSoup
soup = BeautifulSoup(response.content, 'html.parser')

# ==========================================
# STEP 3: Find all books on the page
# ==========================================

print("\n[3] Extracting book data...")

# Find all book articles
books = soup.find_all('article', class_='product_pod')

print(f"    ✓ Found {len(books)} books on the page")

# ==========================================
# STEP 4: Extract data from each book
# ==========================================

book_data = []

for index, book in enumerate(books, 1):
    # Extract book title
    title_tag = book.find('h3').find('a')
    title = title_tag.get('title', 'N/A')
    
    # Extract price
    price_tag = book.find('p', class_='price_color')
    price = price_tag.text if price_tag else 'N/A'
    
    # Extract rating (convert star rating to number)
    rating_tag = book.find('p', class_='star-rating')
    rating_class = rating_tag.get('class') if rating_tag else []
    rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
    rating = rating_map.get(rating_class[1], 0) if len(rating_class) > 1 else 0
    
    # Extract availability
    availability_tag = book.find('p', class_='instock availability')
    availability = availability_tag.text.strip() if availability_tag else 'N/A'
    
    # Store in dictionary
    book_data.append({
        'Rank': index,
        'Title': title,
        'Price': price,
        'Rating': rating,
        'Availability': availability
    })
    
    print(f"    [{index}] {title[:50]}... - {price} - {rating} stars")

# ==========================================
# STEP 5: Convert to DataFrame and save
# ==========================================

print("\n[4] Saving data to CSV...")

# Create DataFrame
df = pd.DataFrame(book_data)

# Save to CSV
csv_filename = 'books_data.csv'
df.to_csv(csv_filename, index=False)

print(f"    ✓ Data saved to {csv_filename}")

# ==========================================
# STEP 6: Show summary statistics
# ==========================================

print("\n[5] Summary Statistics:")
print("-" * 30)

# Count books by rating
print(f"Total books scraped: {len(df)}")
print(f"Average rating: {df['Rating'].mean():.2f}/5")

# Count by rating
print("\nBooks by rating:")
for rating in range(5, 0, -1):
    count = len(df[df['Rating'] == rating])
    print(f"    {rating} stars: {count} books")

# Price range
df['Price_Numeric'] = df['Price'].str.replace('£', '').astype(float)
print(f"\nPrice range: £{df['Price_Numeric'].min():.2f} - £{df['Price_Numeric'].max():.2f}")
print(f"Average price: £{df['Price_Numeric'].mean():.2f}")

print("\n" + "=" * 50)
print("SCRAPING COMPLETED SUCCESSFULLY!")
print("=" * 50)