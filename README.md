# Asynchronous Price Monitor with Live Discord Alerts

I built this script to solve a common automation problem: monitoring an online store for price drops and getting notified immediately without having to look at an Excel sheet or refresh a browser all day. 

The program runs as a continuous background service, scanning the catalog every hour and parsing the data to find specific deals based on custom price and rating thresholds.

## How the Application Works

The code handles the automation pipeline in three main steps: session handling, data evaluation, and message dispatching.

### 1. Browser Sessions and Content Management
Since modern e-commerce sites rely heavily on JavaScript to load their items, standard HTTP tools often return empty pages. To fix this, the script runs a headless browser session using Playwright. It manages pagination dynamically by identifying and clicking the navigation controls ("Forward") and waits for the page to be completely idle before analyzing the content.

### 2. Data Extraction and Filtering
Once the HTML is captured, the script passes it to BeautifulSoup to process the product details:
* Price Normalization: It strips currency symbols and cleans up spaces, converting the text into floating-point numbers so Python can perform mathematical comparisons.
* Dynamic Rating Extraction: Instead of reading text scales, the script counts the exact density of vector graphics (the `<svg>` star elements) inside the rating layout.
* Valuation Check: It runs both metrics through a quick conditional filter to capture only the items that cost 20.00€ or less and have at least a 4-star rating.

### 3. Loop Resilience and API Delivery
The engine is wrapped inside a continuous `while True` loop that executes a full sweep and then rests for exactly 60 minutes using `asyncio.sleep(3600)`. 

To prevent data issues, the script flushes the tracking list at the start of every cycle so you never receive duplicate notifications. It is also protected by error boundaries: if the target website goes down or a connection times out, the code catches the exception and guarantees that the browser instance closes safely to protect your system's RAM before restarting the hourly countdown.

Whenever a product hits the exact criteria, the script structures a text layout and sends a direct POST request to a Discord Webhook, displaying the deal on your phone or desktop instantly.

## Tech Stack

* Browser Automation: Playwright (Python Async API)
* Parsing: BeautifulSoup4
* HTTP Deliveries: Requests

---
*Feel free to adjust the sleep timer, change the pricing variables, or target a completely different category to test how the system processes data.*
