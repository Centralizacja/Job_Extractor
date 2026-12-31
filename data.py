from bs4 import BeautifulSoup
import requests
import time


def tryTooManyConnect(link):
    """
    tryTooManyConnect(string) --> Requests

    If code 429 appears, try to connect to the same link with increasing delays in between to try and connect.
    Throw TimeoutError if it still produces 429 after 5 attempts
    """
    for n in range(1,6):
        t = n**2
        req = requests.get(link)
        if req.status_code!=429:
            return req
        print(f"Failed connection 429\nWaitng {t} seconds...\n")
        time.sleep(t)
    
    raise TimeoutError("Still too many requests to server")

def getRetryAfterSeconds(req, defualt=10):
    """
    
    """
    header = req.headers.get("Retry-After")

    


file = open("links.txt")
file.readline()
for link in file:
    link.replace("\n", "")
    if link.startswith("http")==False:
        continue

    req = requests.get(link)
    print(link)
    print(req.status_code)
    if req.status_code==429:
        print(req.headers.get("Retry-After"))
        break
    """if req.status_code==429:
        try:
            req = tryTooManyConnect(link)
        except Exception:
            print("Could not connect 429 (too many requests)")
            continue"""
        
    if req.status_code != 200:
        print("Could not connect 200")
        continue


    req.close
