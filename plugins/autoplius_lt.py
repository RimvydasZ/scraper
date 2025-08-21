# main domain: autoplius.lt
# main url: https://www.autoplius.lt/
# main page: https://www.autoplius.lt/
import requests
from bs4 import BeautifulSoup

class AutopliusLt:
    def __init__(self):
        self.base_url = "https://www.autoplius.lt/"
        self.session = requests.Session()
        self.response = requests.get(self.base_url)
        self.domain = "autoplius.lt"

    def deduplicate_urls(self, urls):
        return list(set(urls))

    def get_main_page(self):
        return self.response.text
    # Get all category ids to get category quick search urls
    def get_category_ids(self):
        soup = BeautifulSoup(self.response.text, "html.parser")
        category_ids = []
        category_items = soup.find("div", class_="main-categories").find_all("div", class_="category-item")
        if category_items is not None:
            for data_id in category_items:
                category_ids.append(data_id.attrs["data-id"])
        else:
            return None
        return category_ids

    # Get all category quick search urls
    def get_category_quick_search_urls(self):
        category_ids = self.get_category_ids()
        category_quick_search_urls = []
        for category_id in category_ids:
            category_quick_search_urls.append(f"https://static.autoplius.lt/static/5/quick-search/{category_id}?locale=lt")
        return self.deduplicate_urls(category_quick_search_urls)
    
    # Get all category urls for whole website
    def get_category_urls(self):
        category_quick_search_urls = self.get_category_quick_search_urls()
        category_urls = []
        for category_url in category_quick_search_urls:
            response = requests.get(category_url)
            soup = BeautifulSoup(response.text, "html.parser")
            category_url = soup.find("form").attrs["action"]
            category_urls.append(category_url)
        return self.deduplicate_urls(category_urls)
    
    # Get all listings urls from one page
    def get_listings_from_one_page(self, page_url):
        response = requests.get(page_url)
        soup = BeautifulSoup(response.text, "html.parser")
        listings = soup.find_all("div", class_="auto-lists")
        listings_urls = []
        if listings is not None:
            for listing in listings:
                listing_url = listing.find("a").attrs["href"]
                listings_urls.append(listing_url)
                # listing_title = listing.find("a").text
                # listing_price = listing.find("span", class_="price").text
                # listing_year = listing.find("span", class_="year").text
                # listing_mileage = listing.find("span", class_="mileage").text
                # listing_engine = listing.find("span", class_="engine").text
        else:
            return None
        return listings_urls
    
    