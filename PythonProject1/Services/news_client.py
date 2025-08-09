import http.client
import json

conn = http.client.HTTPSConnection("api.collectapi.com")
headers = {
    'content-type': "application/json",
    'authorization': "apikey 5wqQMs4Byb5FVL46KyTrcn:2L5SyziTl1e3uVBtJMJ8gM"
    }

def get_news():
    conn.request("GET", "/news/getNews?country=tr&tag=general", headers=headers)
    res = conn.getresponse()
    data = res.read()
    json_data = data.decode("utf-8")

    news_obj = json.loads(json_data)
    return news_obj