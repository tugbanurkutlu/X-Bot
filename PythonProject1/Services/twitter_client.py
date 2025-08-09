from requests_oauthlib import OAuth1Session
import os
import json
import random

consumer_key = "XiwJlEScmuMwWSEtK4QNSRw47"
consumer_secret = "h4eGLp5CxQ4WQ6E8JAh2ie6cMIhJQRKOACHcl7hMebtYWEI4xT"
access_token = "1789282239601160192-LyT9nO68bkszngRq0NmJdqqJ1Bc2kU"
access_token_secret =  "cC5Y6kgbUVbmvTZjh4CgqbRBEIE7u4csrXbxjUVRwAfEG"
oauth = OAuth1Session(consumer_key, client_secret=consumer_secret)
oauth = OAuth1Session(
    consumer_key,
    client_secret=consumer_secret,
    resource_owner_key=access_token,
    resource_owner_secret=access_token_secret,
)

def send_tweet(text):
    rastgele_sayi = random.randint(10, 99)
    # aynı tweet'i tekrar atmaya çalıştığında twitter, hata dönüyor. benzer içerik atamazsın diye.
    # bu sorunu çözmek için rastgele sayı ürettim 10-99 arasında.
    # üretilen sayıyı tweet içeriğine dahil ettim.
    text = str(rastgele_sayi) + " - " + text[:275]
    payload = {"text": text}
    response = oauth.post(
        "https://api.x.com/2/tweets",
        json=payload,
    )
    if response.status_code != 201:
        headers_dict = dict(response.headers)  # CaseInsensitiveDict → dict
        print("Response headers (JSON):")
        print(json.dumps(headers_dict, indent=2))  # Güzel formatlı yazdır
        raise Exception(
            "Request returned an error: {} {}".format(response.status_code, response.text)
        )
