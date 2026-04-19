# Python Web Scraper - Books to Scrape

## Project Overview
A Python web scraper that extracts book data from books.toscrape.com (a safe, practice website for web scraping).

## Skills Demonstrated
- Web scraping with BeautifulSoup
- HTTP requests with Requests library
- HTML parsing and data extraction
- Data cleaning and transformation
- CSV export with Pandas

## Data Extracted
| Field | Description |
| :--- | :--- |
| Rank | Position on page |
| Title | Book title |
| Price | Price in GBP |
| Rating | Star rating (1-5) |
| Availability | Stock status |

## Sample Output
Total books scraped: 20
Average rating: 2.85/5

Books by rating:
    5 stars: 4 books
    4 stars: 4 books
    3 stars: 3 books
    2 stars: 3 books
    1 stars: 6 books

Price range: £13.99 - £57.25
Average price: £38.05


## Key Insights
- Most books are rated 2-3 stars
- Price range shows significant variation (£20-£57)
- Average price is £37.52

## Technologies Used
| Tool | Purpose |
| :--- | :--- |
| Python | Core programming |
| Requests | Fetch web pages |
| BeautifulSoup | Parse HTML |
| Pandas | Data manipulation and CSV export |

## How to Run
```bash
pip install requests beautifulsoup4 pandas
python book_scraper.py