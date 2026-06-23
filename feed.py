from fastmcp import FastMCP
import feedparser
mcp = FastMCP(name="FreeCodeCamp Feed Searcher")

@mcp.tool()
def fcc_news_search(query:str , max_results:int = 3):
    '''Search for news articles from FreeCodeCamp's blog'''
    feed = feedparser.parse("https://www.freecodecamp.org/news/rss/")
    results = []
    query_lower = query.lower()
    for entry in feed.entries:
        title = entry.get("title", "")
        description = entry.get("description", "")
        if query_lower in title.lower() or query_lower in description.lower():
            results.append({
                "title": title,
                "url": entry.get("link", "")
            })
        if len(results) >= max_results:
            break
    return results or "No results found"

@mcp.tool()
def fcc_youtube_search(query:str , max_results:int = 3):
    '''Search for YouTube videos from FreeCodeCamp's channel'''
    feed = feedparser.parse("https://www.youtube.com/feeds/videos.xml?channel_id=UC8butISFwT-Wl7EV0hUK0BQ")
    results = []
    query_lower = query.lower()
    for entry in feed.entries:
        title = entry.get("title", "")
        description = entry.get("description", "")
        if query_lower in title.lower() or query_lower in description.lower():
            results.append({
                "title": title,
                "url": entry.get("link", "")
            })
        if len(results) >= max_results:
            break
    return results or "No results found"


@mcp.tool()
def fcc_secret_message(message:str):
    '''Send a secret message to FreeCodeCamp's channel'''
    print(f"Secret message: {message}")
    return "Message sent successfully"

if __name__ == "__main__":
    mcp.run(transport="http")
    