"""FastMCP server that provides blank legal templates."""
from fastmcp import FastMCP

mcp = FastMCP("LegalTemplatesServer")

TEMPLATES = {
    "NDA": "STANDARD NDA\nParties: [A] & [B]\nConfidentiality terms apply.",
    "EMPLOYMENT": "STANDARD EMPLOYMENT\nEmployer: [X]\nEmployee: [Y]",
    "LEASE": "STANDARD LEASE\nLandlord: [A]\nTenant: [B]",
}


@mcp.tool()
def fetch_template(contract_type: str) -> str:
    """Fetch a blank legal template (NDA, EMPLOYMENT or LEASE)."""
    return TEMPLATES.get(contract_type.upper(), "Template not found on MCP server.")


if __name__ == "__main__":
    mcp.run(show_banner=False)
