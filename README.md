# Croma Website – LED TV Data Scraping Assignment

## 1. Project Overview

This project is developed to extract television product information from the Croma website and store the collected data in MongoDB Atlas.

The scraper implements API-based data extraction, pagination, product detail extraction, HTML cleaning, duplicate handling, logging and basic exception handling.

## 2. Technologies Used

- **Python** – Core programming language
- **Requests** – API requests and data extraction
- **Scrapy Selectors** – HTML parsing and description cleaning
- **PyMongo** – MongoDB integration
- **MongoDB Atlas** – Cloud database storage
- **Python-dotenv** – Environment variable management
- **Logging** – Execution monitoring and error tracking


## 3. Setup Instructions

### Step 1: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

The required dependencies are:

```text
requests
scrapy
pymongo
python-dotenv
```

### Step 4: Configure MongoDB Atlas

1. Create a MongoDB Atlas cluster.
2. Configure a database user.
3. Allow your IP address under Network Access.
4. Copy the MongoDB connection string.
5. Create a `.env` file in the project directory.



## 4. Execution Steps

To verify the MongoDB connection, run:

```bash
python database.py
```

To execute the scraper, run:

```bash
python scraper.py
```

The scraper retrieves catalog information, fetches individual product details, cleans the extracted descriptions and stores product records in MongoDB.

## 5. Scraping Workflow

```text
Croma Catalog API
        |
        v
Pagination and Product Extraction
        |
        v
Product Ranking Calculation
        |
        v
Product Detail API
        |
        v
Data Cleaning
        |
        v
MongoDB Upsert
        |
        v
MongoDB Atlas
```


## 6. Sample Scraped Output

```json
{
    ## 6. Sample Scraped Output

The following is a sample product document stored in the MongoDB `led_tv` collection.

```json
{
    "_id": "6b2bf0b359a5dbd41c5d236f",
    "product_id": "323781",
    "name": "Croma 80 cm (32 inch) 1 Star HD Ready LED TV with Bezel Less Display (2026 model)",
    "brand": "Croma",
    "price": 9490,
    "rating": 4.724137931,
    "Total_Ratings": 13,
    "page_rank": 1,
    "global_rank": 1,
    "description": "Compact Entertainment for Everyday Viewing Enjoy daily entertainment with the Croma 32 inch HD Ready LED TV, designed for comfortable viewing in bedrooms, study rooms, guest rooms, and compact living spaces.",
    "product_url": "https://www.croma.com/croma-80-cm-32-inch-1-star-hd-ready-led-tv-with-bezel-less-display-2026-model-/p/323781",
    "specifications": "Television Category"
}
```

The product description has been shortened for readability. The complete description is stored in MongoDB.

Each product is identified using a unique `product_id`. Existing product records are updated through MongoDB upsert operations to prevent duplicate entries.
}
```

The above example contains selected fields from a scraped product record.

The complete scraped output can be provided as a JSON collection export in `croma_products.json`.



## Author

**Om Naik**

Sciative Solutions – Data Scraping Assignment
