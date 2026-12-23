from database import insert_product
from scrapy import Selector
import logging
import requests
from datetime import datetime
from pathlib import Path


timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)
log_file_path = log_dir / f'croma_scraper_{timestamp}.log'

logging.basicConfig(
    filename= log_file_path,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


catelog_url = "https://api.croma.com/searchservices/v1/category/997"

detail_url = 'https://api.croma.com/catalog/v1/product/detail'

all_products = []
codes = []
params = {
    "currentPage": 0,
    "query": ":relevance",
    "fields": "FULL",
    "channel": "WEB",
    "channelCode": "400049"
}

response = requests.get(catelog_url, params=params, timeout=30)
data = response.json()

total_pages = data["pagination"]["totalPages"]
logging.info(f"Total pages found: {total_pages}")



def clean_html(html):
    if not html:
        return None
    selector = Selector(text=html)
    text = selector.xpath('//text()').getall()
    combined_text = ' '.join(text)
    split_text = combined_text.split()
    cleaned_text = ' '.join(split_text)
    return cleaned_text


for page in range(total_pages):
    params["currentPage"] = page
    url = requests.get(catelog_url, params=params, timeout=50)
    data = url.json()


    products = data["products"]
    current_page = data["pagination"]["currentPage"]
    page_size = data["pagination"]["pageSize"]


    for page_rank , product in enumerate(products,start = 1):
        global_rank = current_page * page_size + page_rank

        # print(
        #     product['code'],
        #     product['manufacturer'],
        #     page_rank,
        #     global_rank
        # )

        product_data = {
       "product_id": product.get("code"),
       "name": product.get("name"),
       "brand": product.get("manufacturer"),
       "price": (product.get("price") or {}).get("value"),
       "rating": product.get("averageRating"),
       "page_rank": page_rank,
       "global_rank": global_rank,
       "product_url": "https://www.croma.com" + product.get("url", "")

      
}

        all_products.append(product_data)
        


logging.info(f"Total products found: {len(all_products)}")

for i in range(len(all_products)):
    params = {
        "productCode": all_products[i]["product_id"]
    }
    try:
        response = requests.get(detail_url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()

    except requests.exceptions.HTTPError as http_err:
        logging.error(f"error occurred {http_err}")   
        continue 
    
    except requests.exceptions.Timeout as timeout_err:
        logging.error(f"Timeout occurred: {timeout_err}")
        continue

    all_products[i]["description"] = clean_html(data.get("description"))
    all_products[i]["Total_Ratings"] = data.get("finalReviewRatingCount")
    all_products[i]["specifications"] = data["classifications"][0]['name']


    insert_product(all_products[i])
    print("Saved",all_products[i]["product_id"])
    logging.info(f"Into MongoDB: {all_products[i]['product_id']}")

















    
    
      