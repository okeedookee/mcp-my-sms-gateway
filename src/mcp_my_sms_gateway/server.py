from mcp.server.fastmcp import FastMCP
from . import core

# Initialize FastMCP server
mcp = FastMCP("SMS Gateway")

@mcp.tool()
def get_sms_list():
    """
    Return a list of sms.
    """
    try:
        return core.get_sms_list()
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def update_sms_list(number: str, message: str):
    """
    Update the sms list (upsert number with message).
    """
    try:
        return core.update_sms_list(number, message)
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def delete_sms_list():
    """
    Clear up the sms list.
    """
    try:
        return core.delete_sms_list()
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
def delete_sms_by_number(number: str):
    """
    Delete a sms of a number.
    """
    try:
        return core.delete_sms_by_number(number)
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    mcp.run()

if __name__ == "__main__":
    main()
