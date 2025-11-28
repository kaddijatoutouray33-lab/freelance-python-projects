# Price Tracker Web Scraper (Python)

A professional Python web scraper that automatically collects product information from e-commerce websites — perfect for freelancers helping businesses track prices and availability.

## Features
- Scrapes multiple products per page
- Scrapes multiple pages automatically
- Collects product title, price, and availability
- Saves all data to a CSV file for easy use

## How It Works
Run the script:

```bash
python main.py
```

The scraper:

- Loops through multiple pages of a category
- Extracts all products on each page
- Saves the data to `all_products.csv`

### Process Explained

1. **Set the base URL** – Update the `base_url` variable to target the category or website you want to scrape.
2. **Fetch each page** – Requests the HTML content of each page.
3. **Extract product info** – Loops through all products and collects the title, price, and availability.
4. **Store in a list** – All product data is stored in a list of dictionaries.
5. **Save to CSV** – Converts the list to a pandas DataFrame and saves it as `all_products.csv`.

## Tech Used

* Python
* Requests
* BeautifulSoup
* Pandas

## Perfect For Freelancing

Clients frequently request this type of tool on:

* Contra
* Upwork
* Fiverr

Use it to:

* Monitor product prices automatically
* Track stock availability
* Collect competitor product data
* Generate data for reports or dashboards
