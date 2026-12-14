import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "Egyptian Stock Market",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 8000))
)

@mcp.tool()
def calculate_profit_loss(
    shares: int,
    buy_price: float,
    current_price: float
) -> dict:
    """Calculate stock profit or loss."""

    investment = shares * buy_price
    current_value = shares * current_price
    profit = current_value - investment

    percentage = (
        profit / investment * 100
        if investment else 0
    )

    return {
        "shares": shares,
        "investment": round(investment, 2),
        "current_value": round(current_value, 2),
        "profit_loss": round(profit, 2),
        "percentage": round(percentage, 2)
    }


@mcp.tool()
def calculate_target_profit(
    shares: int,
    buy_price: float,
    target_price: float
) -> dict:
    """Calculate expected profit at target price."""

    profit = shares * (target_price - buy_price)

    return {
        "expected_profit": round(profit, 2),
        "target_price": target_price
    }


@mcp.tool()
def server_status() -> str:
    """Check MCP server status."""
    return "Egyptian Stock Market MCP Server is running."


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
