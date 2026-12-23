Croma Website - LED TV Data Scraping Assignment

1. Project Overview

The objective of this project is to extract television product data from the Croma website and store it in MongoDB Atlas.

The scraper uses APIs to retrieve product information, handles pagination, calculates product rankings, cleans product descriptions and stores the data in MongoDB. Duplicate records are handled using a unique product ID and upsert operations.

2. Technologies Used

- Python
- Requests
- Scrapy Selectors
- PyMongo
- MongoDB Atlas
- Python-dotenv
- Logging

3. Setup Instructions

Step 1: Create a virtual environment

    python -m venv venv

Activate the virtual environment on Windows:

    .\venv\Scripts\Activate.ps1

Step 2: Install the required dependencies

    pip install -r requirements.txt

Dependencies:

- requests
- scrapy
- pymongo
- python-dotenv

Step 3: Configure MongoDB Atlas

- Create a MongoDB Atlas cluster.
- Create a database user.
- Allow your IP address under Network Access.
- Copy the MongoDB connection string.
- Create a .env file in the project directory.

Add the following variable to the .env file:

MONGO_URI=your_mongodb_connection_string

Replace the placeholder with your actual connection string. Do not share the .env file publicly.

4. Execution Steps

To check the MongoDB connection, run:

    python database.py

To execute the scraper, run:

    python scraper.py

The scraped product data is stored in the led_tv collection inside the croma_db database.

5. Scraping Workflow

- Fetch product data from the Croma catalog API.
- Retrieve the total number of pages.
- Iterate through each catalog page.
- Extract product information and calculate page-wise and global rankings.
- Fetch additional product details using the product ID.
- Remove HTML tags and unnecessary spaces from descriptions.
- Store the processed data in MongoDB.
- Update existing records if the same product ID is found.

Logging is used to track successful operations and HTTP errors during execution.

6. Sample Scraped Output
   
```json
    {
        "product_id": "323781",
        "name": "Croma 80 cm (32 inch) 1 Star HD Ready LED TV with Bezel Less Display (2026 model)",
        "brand": "Croma",
        "price": 9490,
        "rating": 4.724137931,
        "Total_Ratings": 13,
        "page_rank": 1,
        "global_rank": 1,
        "description": "Compact Entertainment for Everyday Viewing Enjoy daily entertainment with the Croma 32 inch HD Ready LED TV.",
        "product_url": "https://www.croma.com/croma-80-cm-32-inch-1-star-hd-ready-led-tv-with-bezel-less-display-2026-model-/p/323781",
        "specifications": "Television Category"
    }
```

The above example represents a sample product stored in MongoDB. The description has been shortened for readability.
The mongodb export is placed at export/croma_db.led_tv.json 

7. Limitations

Some product fields may be unavailable in the API response. Product prices, ratings and rankings may change over time. The current catalog endpoint covers Televisions & Accessories, and LED-specific filtering has not been verified.

Author

Om Naik

Sciative Solutions - Data Scraping Assignment
