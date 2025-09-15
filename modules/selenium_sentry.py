import requests
import os
from urllib.parse import urlparse

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


class Page:

    observable_tag = None
    observable_tags = None

    def __init__(self, url, driver_options={"page_load_strategy": "edge"}):
        options = Options()
        options.page_load_strategy = driver_options.get("page_load_strategy")
        options.add_argument("--headless") if driver_options.get("demon") else None

        self._driver = webdriver.Chrome(options=options)
        self._driver.get(url)

    def find_tags(self, css_selector) -> list:
        self.observable_tags = self._driver.find_elements(By.CSS_SELECTOR, css_selector)

    def change_page(self, new_url):
        self._driver.get(new_url)

    def extract_all_urls(self, named=False) -> list:
        urls = []

        for element in self.observable_tags:
            if element.get_attribute("src") is not None:
                if named:
                    urls.append(
                        {
                            "url": element.get_attribute("src"),
                            "name": element.parent.text,
                        }
                    )
                else:
                    urls.append(element.get_attribute("src"))
            elif element.find_element("source"):
                if named:
                    urls.append(
                        {
                            "url": element.find_element("source").get_attribute("src"),
                            "name": element.parent.text,
                        }
                    )
                else:
                    urls.append(element.find_element("source").get_attribute("src"))
    
    def filter_urls(self):
        pass

    def download_url_files(self):
        pass