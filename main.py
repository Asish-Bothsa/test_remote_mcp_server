from fastmcp import FastMCP
import random
import json


mcp=FastMCP("simple server")

@mcp.tool
def add(a:int,b:int)->int:
    """Add two numbers
    Args:
    a:first number
    b:second number
    returns: sum of a and b
    """
    return a+b
@mcp.tool
def random_number(min_val:int =1,max_val:int =100)->int:
    """Generate a random number between 1 and 100
    returns: random number
    """
    return random.randint(min_val,max_val)

@mcp.resource("info://server")
def server_info()->str:
    """Get server information
    returns: server information in json format
    """
    info={
        "name":"simple server",
        "version":"1.0.0",
        "description":"A simple server using FastMCP",
        "tools":["add","random_number"],
        "authors":["Your Name"],
        "license":"MIT"
        
    }
    return json.dumps(info,indent=2)


if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)
    
