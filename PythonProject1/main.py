from Services import twitter_client
from Services import news_client


news = news_client.get_news()
news = news["result"]
new = news[0]

new_url = new["url"]
new_title = new["name"]
new_summary = new["description"]

tweet_text = f"""{new_title} {new_url}"""

twitter_client.send_tweet(tweet_text)
