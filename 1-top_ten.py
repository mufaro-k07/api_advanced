#!/usr/bin/python3
import requests

def top_ten(subreddit):
    """Print the titles of the first 10 hot posts for a given subreddit.
    If subreddit is invalid, print None.
    """

    # Creating the custom user agent to access the api
    headers = {
        "User-Agent": "linux:top.ten:v1.0 (by u/mufaro-k07)"
    }

    url = f"https://www.reddit.com/r/{subreddit}/hot.json?limit=10"

    response = requests.get(url, headers=headers, allow_redirects=False)

    # If subreddit is invalid, then Reddit returns status 302 or 404 or 403
    if response.status_code != 200:
        print(None)
        return

    try:
        posts = response.json().get("data").get("children")
    except Exception:
        print(None)
        return

    # Printing top ten
    for post in posts:
        print(post.get("data").get("title"))