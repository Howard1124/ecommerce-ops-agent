from src.agent.rag import retrieve_policy
from src.mcp_server.server import lookup_order, check_inventory

def test_rag_citation():
    res = retrieve_policy("七天內可以退貨嗎", top_k=2)
    assert len(res) >= 1
    assert res[0]["source"] == "data/kb/policies.md"

def test_mcp_tools():
    order = lookup_order("ORD-1001")
    assert order["amount"] == 1590
    stock = check_inventory(order["item"])
    assert "stock" in stock