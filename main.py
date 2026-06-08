from fastmcp import FastMCP
import random

mcp = FastMCP("Simple Calculator Server")



@mcp.tool
def add(a: int ,b: int) -> int:
    """
        Add two numbers together

        Args:
            a: First number
            b: Second number
        Returns:
            The Sum of a and b    
    """
    return a+b

@mcp.tool
def random_number(min_val: int =1,max_val:int= 100) -> int:
    """ 
      Generate a random number with in a range

      Args:
          min_val: Minimum values (default:1)
          min_val: Maximum values (default:100)
      
      Returns:
        A random integer between min_val and max_val
    """
    return random.randint(min_val,max_val)

# Resources of the server information 
@mcp.resource("info://server")
def server_info() -> str:
    "Get information about the server"
    info={
        "name":"Simple Calculator Server",
        "version":"1.0.0",
        "description":"A basic MCP Server with the tool",
        "tools":["add","random_number"],
        "Author":"Builder name"
    }


if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)
