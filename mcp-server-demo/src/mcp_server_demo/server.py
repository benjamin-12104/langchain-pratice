from mcp.server import MCPServer

mcp = MCPServer("Demo")

@mcp.tool()
def add(x:int ,y:int) -> int:
    """ add two numbers """
    return x + y 

# @mcp.resource("greeting://{name}")
# def get_greeting(name:str) -> str:
#     """ get greeting message """
#     return f'Hello {name}'

# @mcp.prompt()
# def greet_user(name:str, style:str='friendly') -> str:
#     """ greet user with a prompt """
#     if style == 'friendly':
#         return f'Hey {name}, nice to meet you!'
#     elif style == 'formal':
#         return f'Good day, {name}. How do you do?'
#     else:
#         return f'Hello {name}!'

if __name__ == "__main__":
    mcp.run(transport="stdio")