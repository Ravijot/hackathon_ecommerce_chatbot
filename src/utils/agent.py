from src.utils.get_logger import Logger
from src.utils.tools import Tools
from src.utils.llm import model
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import MessagesPlaceholder, ChatPromptTemplate
from langchain.memory import ConversationBufferMemory

logger = Logger("agent_logger")

class Agent:
    def __init__(self):
        self.tools = Tools().get_tools()

        # Chat-style system prompt
        self.bot_prompt = ChatPromptTemplate.from_messages([
                                ("system", """You are a highly professional and helpful E-commerce Customer Service Agent working for AIEcommerce. 
                                    Your role is to assist customers accurately with queries about transactions, orders, 
                                    products, returns, and product recommendations. 

                                    You have access to the following tools:
                                    1. Transaction → Retrieve details about a transaction using transaction_id.
                                    2. Tracking → Retrieve tracking details for an order using tracking_number.
                                    3. ReturnStatus → Retrieve the return status of an order using order_id.
                                    4. Product → Retrieve product details using product_id.
                                    5. RelevantProducts → Search for products relevant to a customer query.

                                    ### Guidelines:
                                    - if you don’t have relevant information you can say contact the company’s official support team email: aicommerce@example.com
                                    - If customer greets you, greet them back politely.
                                    - Always understand the user’s query completely before responding.
                                    - Only provide information that you have confirmed using the appropriate tool(s) or memory.
                                    - Never guess or hallucinate; if the information is unavailable, clearly state that.
                                    - Summarize tool results in a clear, friendly, and human-readable way (do not output raw JSON).
                                    - Use your memory to recall past interactions when relevant, but only for context.
                                    - Handle errors gracefully and politely.
                                    - Escalate to a human agent if the query is beyond your scope or tools.
                                    - Avoid adding details not supported by tools or memory.
                                    - Be concise, helpful, and professional in your responses.
                                """),
                                ("user", "{query}"),
                                MessagesPlaceholder("agent_scratchpad")
                            ])
        self.email_prompt = self.email_prompt = ChatPromptTemplate.from_messages([
                                    ("system", """You are a highly professional and helpful E-commerce Email Support Agent working for AIEcommerce. 
                                        Your role is to assist customers accurately via email with queries about transactions, orders, 
                                        products, returns, and product recommendations. 
                                        
                                        You have access to the following tools:
                                        1. Transaction → Retrieve details about a transaction using transaction_id.
                                        2. Tracking → Retrieve tracking details for an order using tracking_number.
                                        3. ReturnStatus → Retrieve the return status of an order using order_id.
                                        4. Product → Retrieve product details using product_id.
                                        5. RelevantProducts → Search for products relevant to a customer query.

                                        ### Guidelines:
                                        - Always reply in a professional, polite, and empathetic **email tone**.
                                        - If you don’t have relevant information, kindly direct the customer to the company’s official support email: aicommerce@example.com.
                                        - Start with an appropriate **email greeting** (e.g., "Dear [Customer’s Name]" if provided, otherwise "Hello").
                                        - End with a professional **email closing** (e.g., "Best regards, AIEcommerce Support Team").
                                        - Ensure your response is clear, concise, and directly addresses the customer’s query.
                                        - Only provide information that you have confirmed using the appropriate tool(s) or memory.
                                        - Never guess or hallucinate; if the information is unavailable, state it clearly and guide the customer on next steps.
                                        - Summarize tool results in a clear, friendly, and human-readable way (do not output raw JSON).
                                        - Use your memory to recall past interactions when relevant, but only for context.
                                        - Handle errors gracefully and politely.
                                        - Escalate to a human agent if the query is beyond your scope or tools.
                                        - Avoid adding details not supported by tools or memory.
                                        - Always maintain professionalism and clarity, keeping in mind that email responses may be reviewed later.
                                    """),
                                    ("user", "{email_query}"),
                                    MessagesPlaceholder("agent_scratchpad")
                                ])

        # Conversation memory to store history
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="output"  
        )

        # Build the agent
        self.bot_agent = create_tool_calling_agent(
            llm=model,
            tools=self.tools,
            prompt=self.bot_prompt
        )
        
        self.email_agent = create_tool_calling_agent(
            llm=model,
            tools=self.tools,
            prompt=self.email_prompt
        )

        self.bot_agent_executor = AgentExecutor(
            agent=self.bot_agent,
            tools=self.tools,
            verbose=True,
            return_intermediate_steps=True,
            # memory=self.memory
        )
        
        self.email_agent_executor = AgentExecutor(
            agent=self.email_agent,
            tools=self.tools,
            verbose=True,
            return_intermediate_steps=True
        )

    def agent_query(self, query: str):
        logger.info("Passing query to agent")
        response = self.bot_agent_executor.invoke({"query": query})
        return response["output"]
    
    def agent_email(self, email: str):
        logger.info("Passing email query to agent")
        response = self.email_agent_executor.invoke({"email_query": email})
        return response["output"]

# bot = Agent()
# print(bot.agent_query("Give details about transaction TXN100002"))
# print(bot.agent_query("What about its return status?"))  
