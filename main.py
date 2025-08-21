# import pandas as pd
# import os
# import asyncio
# import time
# import requests
# from bs4 import BeautifulSoup
from plugins.autoplius_lt import AutopliusLt

def main():
    autoplius = AutopliusLt()
    #print("Category quick search urls: " + str(autoplius.get_category_quick_search_urls()))
    print("Category urls: " + str(autoplius.get_category_urls()))

    # TODO: getting antibot protection. try adding session reuse / switch to headless/headfull.
    #print("Listings urls: " + str(autoplius.get_listings_from_one_page("https://autoplius.lt/skelbimai/naudoti-automobiliai?category_id=2&make_id%5B97%5D=1309")))

main()