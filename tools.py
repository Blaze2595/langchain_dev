from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(a: int, b:int) -> float:
    """Tool used to calculate modulus between two numbers"""
    return a%b

