from fastapi import FastAPI, HTTPException
from src.data import transactions
from src.data import tracking
from src.data import return_status
from src.data import product_description
from src.utils.get_logger import Logger

logger = Logger("api_logger")

app = FastAPI()

# Fetch by transaction_id
@app.get("/transactions/{transaction_id}")
def get_transaction(transaction_id: str):
    try:
        logger.info(f"Fetching transaction with ID: {transaction_id}")
        for txn in transactions.transactions:
            if txn["transaction_id"] == transaction_id:
                return txn
        logger.error(f"Transaction not found: {transaction_id}")
        return {"message": "Transaction not found"}
    except Exception as e:
        logger.error(f"Error while fetching transaction: {e}")
        return {"message": "Error while fetching transaction"}

#Fetch by tracking_number   
@app.get("/tracking/{tracking_number}")
def get_tracking(tracking_number: str):
    try:
        logger.info(f"Fetching tracking information for: {tracking_number}")
        for track in tracking.tracking_details:
            if track["tracking_number"] == tracking_number:
                return track
        logger.error(f"Tracking not found: {tracking_number}")
        return {"message": "Tracking not found"}
    except Exception as e:
        logger.error(f"Error while fetching tracking information: {e}")
        return {"message": "Error while fetching tracking information"}

@app.get("/returns/{order_id}")
def get_return_status(order_id: str):
    try:
        logger.info(f"Fetching return status for: {order_id}")
        for ret in return_status.return_status:
            if ret["order_id"] == order_id:
                return ret
        logger.error(f"Return status not found: {order_id}")
        return {"message": "Return status not found"}
    except Exception as e:
        logger.error(f"Error while fetching return status: {e}")
        return {"message": "Error while fetching return status"}

@app.get("/products/{product_id}")
def get_product_description(product_id: str):
    try:
        logger.info(f"Fetching product description for: {product_id}")
        for prod in product_description.product_descriptions:
            if prod["product_id"] == product_id:
                return prod
        logger.error(f"Product not found: {product_id}")
        return {"message": "Product not found"}
    except Exception as e:
        logger.error(f"Error while fetching product description: {e}")
        return {"message": "Error while fetching product description"}

@app.get('/relevant_products/{query}')
def get_relevant_products(query: str):
    try:
        relevant_products = []
        logger.info(f"Searching for products relevant to query: {query}")
        for prod in product_description.product_descriptions:
            str_combined = prod['name'] + " " + prod['description'] + " " + prod['category']
            if query.lower() in str_combined.lower():
                relevant_products.append(prod)
        logger.info(f"Found {len(relevant_products)} relevant products for query: {query}")
        return {"relevant_products": relevant_products}
    except Exception as e:
        logger.error(f"Error while searching for relevant products: {e}")
        return {"message": "Error while searching for relevant products" }