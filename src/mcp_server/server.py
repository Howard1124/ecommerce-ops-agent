from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ecommerce-ops-mcp")

ORDERS = {
    "ORD-1001": {"status": "已送達", "item": "無線藍牙耳機", "amount": 1590, "days_since_delivery": 3},
    "ORD-1002": {"status": "已送達", "item": "機械式鍵盤", "amount": 2890, "days_since_delivery": 12},
}

INVENTORY = {
    "無線藍牙耳機": 24,
    "機械式鍵盤": 5,
}

@mcp.tool()
def lookup_order(order_id: str) -> dict:
    """查詢訂單狀態、商品、金額與送達天數"""
    return ORDERS.get(order_id, {"error": f"找不到訂單 {order_id}"})

@mcp.tool()
def check_inventory(item_name: str) -> dict:
    """查詢商品目前庫存數量"""
    qty = INVENTORY.get(item_name)
    if qty is None:
        return {"error": f"找不到商品 {item_name}"}
    return {"item": item_name, "stock": qty}

if __name__ == "__main__":
    mcp.run()
