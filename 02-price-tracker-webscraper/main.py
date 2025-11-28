import requests
from bs4 import BeautifulSoup
import pandas as pd

# Base URL for Books to Scrape (replace with your target site for freelancing)
base_url = 'https://books.toscrape.com/catalogue/category/books_1/page-{}.html'

# List to store all product data
all_products = []

# Loop through first 5 pages (adjust as needed)
for page in range(1, 6):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Find all products on the page
    products = soup.find_all('article', class_='product_pod')
    
    for product in products:
        title = product.h3.a['title']
        price = product.find('p', class_='price_color').text
        availability = product.find('p', class_='instock availability').text.strip()
        
        all_products.append({
            'Title': title,
            'Price': price,
            'Availability': availability
        })
    
    print(f'✅ Page {page} scraped, {len(products)} products added')

# Save all products to CSV
df = pd.DataFrame(all_products)
df.to_csv('all_products.csv', index=False)
print(f'Scraped a total of {len(all_products)} products and saved to all_products.csv')
