#BuildWithPuch

import os
from fastmcp import FastMCP
from newsapi import NewsApiClient
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

# Load API key from env
NEWS_API_KEY = os.getenv("NEWS_API_KEY", "YOUR_API_KEY")
newsapi = NewsApiClient(api_key=NEWS_API_KEY)

mcp = FastMCP("News Aggregator MCP")

@mcp.tool()
def get_top_headlines(
    query: str = None,
    sources: str = None,
    category: str = None,
    language: str = "en",
    country: str = "us"
) -> dict:
    """
    Fetch top headlines from NewsAPI.
    :param query: Keyword or phrase to search
    :param sources: Comma-separated list of source ids
    :param category: News category (business, entertainment, general, health, science, sports, technology)
    :param language: Language code (e.g., 'en', 'hi')
    :param country: Country code (e.g., 'us', 'in')
    :return: Dictionary with headlines
    """
    articles = newsapi.get_top_headlines(
        q=query,
        sources=sources,
        category=category,
        language=language,
        country=country,
        page_size=5
    )

    return articles

@mcp.tool()
def get_everything(
    query: str,
    sources: str = None,
    domains: str = None,
    from_param: str = None,
    to: str = None,
    language: str = "en",
    sort_by: str = "relevancy",
    page: int = 1
) -> dict:
    """
    Search all news articles.
    :param query: Keyword or phrase to search
    :param sources: Comma-separated list of source ids
    :param domains: Comma-separated list of domains
    :param from_param: Start date (YYYY-MM-DD)
    :param to: End date (YYYY-MM-DD)
    :param language: Language code
    :param sort_by: relevancy, popularity, publishedAt
    :param page: Page number
    :return: Dictionary with articles
    """
    articles = newsapi.get_everything(
        q=query,
        sources=sources,
        domains=domains,
        from_param=from_param,
        to=to,
        language=language,
        sort_by=sort_by,
        page=page,
        page_size=5
    )

    return articles

@mcp.tool()
def get_sources(
    category: str = None,
    language: str = "en",
    country: str = None
) -> dict:
    """
    Get available news sources.
    :param category: Filter by category
    :param language: Language code
    :param country: Country code
    :return: Dictionary with sources
    """
    sources = newsapi.get_sources(
        category=category,
        language=language,
        country=country
    )

    return sources

if __name__ == "__main__":
    mcp.run(
        transport='http',  # Use HTTP transport
        port=8000  # Specify the port to run the MCP server
    )
