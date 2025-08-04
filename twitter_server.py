import os
import tweepy
from fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv()

# ---- Twitter client ----
auth = tweepy.OAuth1UserHandler(
    os.getenv("TWITTER_API_KEY"),
    os.getenv("TWITTER_API_SECRET"),
    os.getenv("TWITTER_ACCESS_TOKEN"),
    os.getenv("TWITTER_ACCESS_SECRET"),
)
api = tweepy.API(auth)
client = tweepy.Client(
    bearer_token=os.getenv("TWITTER_BEARER_TOKEN"),
    consumer_key=os.getenv("TWITTER_API_KEY"),
    consumer_secret=os.getenv("TWITTER_API_SECRET"),
    access_token=os.getenv("TWITTER_ACCESS_TOKEN"),
    access_token_secret=os.getenv("TWITTER_ACCESS_SECRET"),
)

# ---- FastMCP ----
mcp = FastMCP("twitter_assistant")

@mcp.tool()
def post_tweet(text: str) -> str:
    """Post a new tweet."""
    try:
        resp = client.create_tweet(text=text)
        return f"Tweet posted: https://twitter.com/i/status/{resp.data['id']}"
    except Exception as e:
        return f"Error posting tweet: {e}"

@mcp.tool()
def read_timeline(count: int = 10) -> list[str]:
    """Read the authenticated user’s home timeline."""
    tweets = client.get_home_timeline(max_results=count)
    return [f"{t.author_id}: {t.text}" for t in tweets.data] if tweets.data else []

@mcp.tool()
def reply_to_tweet(tweet_id: str, text: str) -> str:
    """Reply to a specific tweet."""
    try:
        client.create_tweet(text=text, in_reply_to_tweet_id=tweet_id)
        return "Reply sent."
    except Exception as e:
        return f"Error replying: {e}"

@mcp.tool()
def send_dm(user_id: str, text: str) -> str:
    """Send a direct message."""
    try:
        client.create_direct_message(participant_id=user_id, text=text)
        return "DM sent."
    except Exception as e:
        return f"Error sending DM: {e}"

@mcp.tool()
def react_to_tweet(tweet_id: str, emoji: str) -> str:
    """Like a tweet (❤️ only)."""
    try:
        client.like(tweet_id)
        return f"Reacted with ❤️ to {tweet_id}"
    except Exception as e:
        return f"Error reacting: {e}"

if __name__ == "__main__":
    mcp.run(host="0.0.0.0", port=8000, transport="streamable-http")