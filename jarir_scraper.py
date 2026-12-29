import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://www.jarir.com/sa-en/"
API_URL = "https://www.jarir.com/api/catalogv2"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json",
}

# 1. Open homepage with BeautifulSoup
home = requests.get(BASE_URL, headers={"User-Agent": HEADERS["User-Agent"]})
soup = BeautifulSoup(home.text, "html.parser")
print("Site:", soup.title.get_text(strip=True))

# 2. Discover all active menu categories
cat_res = requests.get(f"{API_URL}/category/store/sa-en/level/2/size/50", headers=HEADERS)
categories = []
for hit in cat_res.json()["data"]["hits"]["hits"]:
    cat = hit["_source"]
    if cat.get("is_active") and cat.get("include_in_menu"):
        categories.append({"id": cat["id"], "name": cat["name"]})

# 3. Scrape products page by page (40 products per request)
data = []
seen_skus = set()

for cat in categories:
    print("Scraping:", cat["name"])
    for offset in range(0, 10, 40):
        url = f"{API_URL}/product/store/sa-en/category_ids/{cat['id']}/size/40/from/{offset}"
        res = requests.get(url, headers=HEADERS)
        time.sleep(1)

        hits = res.json()["data"]["hits"]["hits"] if res.status_code == 200 else []
        if not hits:
            break

        for hit in hits:
            product = hit["_source"]
            variants = product.get("configurable_children") or [product]

            for item in variants:
                sku = str(item.get("sku") or "")
                if not sku or sku in seen_skus:
                    continue
                seen_skus.add(sku)

                cur = item.get("final_price")
                reg = item.get("regular_price")
                disc = item.get("jb_discount_percentage")
                has_discount = cur is not None and reg is not None and float(reg) > float(cur)

                raw_rating = item.get("starRatings")
                stock = item.get("is_stock_available")
                slug = item.get("url_key") or product.get("url_key") or ""

                data.append({
                    "name": item.get("name") or product.get("name") or "",
                    "brand": item.get("brand") or product.get("brand") or "",
                    "current_price": cur if cur is not None else "",
                    "old_price": reg if has_discount else "",
                    "discount": f"-{disc}%" if (has_discount and disc) else "",
                    "category": cat["name"],
                    "rating": round(float(raw_rating), 1) if raw_rating else "",
                    "availability": "In Stock" if stock == 1 else "Out of Stock" if stock == 0 else "",
                    "sku": sku,
                    "url": f"{BASE_URL}{slug}.html" if slug else "",
                })

# 4. Convert to DataFrame and save CSV
df = pd.DataFrame(data)
df.to_csv("raw_products.csv", index=False, encoding="utf-8-sig")
print("Total products:", len(df))