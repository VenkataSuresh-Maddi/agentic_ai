from mcp.server.fastmcp import FastMCP
import math 
import sys

mcp = FastMCP("Math")

@mcp.tool()
def add(a:float,b:float)->float:
    """Add two numbers together. Use for addition operations."""
    return a+b 

@mcp.tool()
def subtract(a:float,b:float)->float:
    """Subtract the second number from the first number. Use for subtraction operations."""
    return a-b

@mcp.tool()
def multiply(a:float,b:float)->float:
    """Multiply two numbers together. Use for multiplication operations."""
    return a*b

@mcp.tool()
def divide(a:float,b:float)->float | str:
    """Divide the first number by the second number. Use for division operations."""
    if b==0:
        return "ERROR: Cannot divide by zero" 
    return a/b

@mcp.tool()
def square_root(a:float)->float | str:
    """Calculate the square root of a number. Use for square root operations."""
    if a<0:
        return "ERROR: Cannot calculate the square root of a negative number" 
    return math.sqrt(a)

if __name__ == "__main__":
    mcp.run(transport="stdio")