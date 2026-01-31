import requests
from dotenv import load_dotenv
from pydantic import  BaseModel, Field
from langchain_core.tools import StructuredTool, tool
from src.utils.get_logger import Logger

logger = Logger("tools_logger")

class Tranction(BaseModel):
    transaction_id: str = Field(description="The unique identifier for the transaction, with which we can fetch the transaction details")
    
class TrackingNumber(BaseModel):
    tracking_number: str = Field(description="The unique identifier for the order, with which we can fetch the tracking details")
    
class ReturnStatus(BaseModel):
    order_id: str = Field(description="The unique identifier for the order, with which we can fetch the return status")
    
class Product(BaseModel):
    product_id: str = Field(description="The unique identifier for the product, with which we can fetch the product details")
    
class RelevantProducts(BaseModel):
    query: str = Field(description="A search query to find relevant products based on name, description, or category")
    
class Tools:
    
    def __init__(self):
        self.tools = []
        self.add_tool()
        
    def get_transaction(self, transaction_id):
        
        try:
            logger.info("Using Transaction Tool")
            logger.info(f"Fetching transaction details for transaction ID: {transaction_id}")
            logger.info(f"Fetching transaction with ID: {transaction_id}")
            base_url = f"http://127.0.0.1:8000/transactions/{transaction_id}"
            logger.info(f"Base URL: {base_url}")
            response = requests.get(base_url)
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching transaction: {e}")
            return "Error fetching transaction"

    def get_tracking(self, tracking_number):

        try:
            logger.info("Using Tracking Tool")
            logger.info(f"Fetching tracking details for tracking number: {tracking_number}")
            logger.info(f"Fetching tracking information for: {tracking_number}")
            base_url = f"http://127.0.0.1:8000/tracking/{tracking_number}"
            logger.info(f"Base URL: {base_url}")
            response = requests.get(base_url)
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching tracking information: {e}")
            return "Error fetching tracking information"
        
    def get_return_status(self, order_id):

        try:
            logger.info("Using ReturnStatus Tool")
            logger.info(f"Fetching return status for order ID: {order_id}")
            logger.info(f"Fetching return status for: {order_id}")
            base_url = f"http://127.0.0.1:8000/returns/{order_id}"
            logger.info(f"Base URL: {base_url}")
            response = requests.get(base_url)
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching return status: {e}")
            return "Error fetching return status"
    
    def get_product_description(self, product_id):

        try:
            logger.info("Using Product Tool")
            logger.info(f"Fetching product description for: {product_id}")
            base_url = f"http://127.0.0.1:8000/products/{product_id}"
            logger.info(f"Base URL: {base_url}")
            response = requests.get(base_url)
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching product description: {e}")
            return "Error fetching product description"
    
    def get_relevant_products(self, query):

        try:
            logger.info("Using RelevantProducts Tool")
            logger.info(f"Searching for products relevant to query: {query}")
            base_url = f"http://127.0.0.1:8000/relevant_products/{query}"
            response = requests.get(base_url)
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching relevant products: {e}")
            return "Error fetching relevant products"

    def add_tool(self):
        transaction = StructuredTool.from_function(
            func=self.get_transaction,
            name="Transaction",
            description="Useful in getting transaction details",
            args_schema=Tranction,
            return_direct=False,
           
        )
        
        tracking = StructuredTool.from_function(
            func=self.get_tracking,
            name="Tracking",
            description="Useful in getting tracking details",
            args_schema=TrackingNumber,
            return_direct=False,
        )
        return_status = StructuredTool.from_function(
            func=self.get_return_status,
            name="ReturnStatus",
            description="Useful in getting return status of an order",
            args_schema=ReturnStatus,
            return_direct=False,
        )
        product = StructuredTool.from_function(
            func=self.get_product_description,
            name="Product",
            description="Useful in getting product details",
            args_schema=Product,
            return_direct=False,
        )
        relevant_products = StructuredTool.from_function(
            func=self.get_relevant_products,
            name="RelevantProducts",
            description="Useful in getting products relevant to a search query",
            args_schema=RelevantProducts,
            return_direct=False,
        )
        self.tools.append(tracking)
        self.tools.append(transaction)
        self.tools.append(return_status)
        self.tools.append(product)

    def get_tools(self):
        return self.tools

# print(Tools().get_tools()[0])
# print(Tools().get_tools()[0].run("TXN100001"))
# print(Tools().get_tools()[0].run("TRK100002"))