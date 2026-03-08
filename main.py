from fastapi import FastAPI

app = FastAPI()

# Sample product data
products = [
    {"id": 1, "name": "Laptop", "category": "Electronics", "price": 800, "in_stock": True},
    {"id": 2, "name": "Mouse", "category": "Electronics", "price": 20, "in_stock": True},
    {"id": 3, "name": "Keyboard", "category": "Electronics", "price": 50, "in_stock": False},
    {"id": 4, "name": "Notebook", "category": "Stationery", "price": 5, "in_stock": True},
    {"id": 5, "name": "Pen", "category": "Stationery", "price": 2, "in_stock": True},
]

# Home route
@app.get("/")
def home():
    return {"message": "FastAPI Assignment Running"}

# Q1 - Get all products
@app.get("/products")
def get_products():
    return {"products": products, "total": len(products)}

# Q2 - Filter by category
@app.get("/products/category/{category}")
def get_category(category: str):
    result = [p for p in products if p["category"].lower() == category.lower()]
    return {"category": category, "products": result, "total": len(result)}

# Q3 - In stock products
@app.get("/products/instock")
def instock_products():
    result = [p for p in products if p["in_stock"]]
    return {"in_stock_products": result, "count": len(result)}

# Q4 - Store summary
@app.get("/store/summary")
def store_summary():
    in_stock = len([p for p in products if p["in_stock"]])
    out_stock = len(products) - in_stock
    categories = list(set([p["category"] for p in products]))

    return {
        "store_name": "My Store",
        "total_products": len(products),
        "in_stock": in_stock,
        "out_of_stock": out_stock,
        "categories": categories
    }

# Q5 - Search product
@app.get("/products/search/{keyword}")
def search_product(keyword: str):
    result = [p for p in products if keyword.lower() in p["name"].lower()]
    return {"keyword": keyword, "results": result, "total_matches": len(result)}


# Q6 Deals endpoint
@app.get("/products/deals")
def best_deals():
    cheapest = min(products, key=lambda x: x["price"])
    expensive = max(products, key=lambda x: x["price"])

    return {
        "best_deal": cheapest,
        "premium_product": expensive
    }