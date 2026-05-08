from langchain.tools import tool


@tool
def mock_searxng_search(query: str) -> str:
    """
    Mock search engine returning fake news headlines.
    """

    query = query.lower()

    if "ai" in query:
        return """
        OpenAI launches autonomous coding agent.
        AI startups replace thousands of support jobs.
        """

    elif "crypto" in query:
        return """
        Bitcoin hits all-time high amid ETF optimism.
        Ethereum adoption surges among institutions.
        """

    elif "finance" in query or "market" in query:
        return """
        Federal Reserve signals possible rate cuts.
        Tech stocks rally after inflation cools.
        """

    else:
        return """
        Global debates continue around technology and society.
        """