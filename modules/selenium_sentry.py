import requests
import os
from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options


class Page:

    observable_tag = None
    observable_tags = None

    def __init__(
        self, url, driver_options={"page_load_strategy": "eager", "demon": True}
    ):
        options = Options()
        options.page_load_strategy = driver_options.get("page_load_strategy")
        options.add_argument("--headless") if driver_options.get("demon") else None

        self._driver = webdriver.Chrome(options=options)
        self._driver.get(url)
        self._driver.implicitly_wait(1)

    def find_tags(self, css_selector) -> list:
        self.observable_tags = self._driver.find_elements(By.CSS_SELECTOR, css_selector)

    def change_page(self, new_url):
        self._driver.get(new_url)

    def extract_all_urls(self, named=False) -> list:
        def find_first_texted_parent(element):
            text = ''

            while text == '':
                text = element.find_element(By.XPATH, "..").text
                element = element.find_element(By.XPATH, "..")

            return text

        urls = []

        for element in self.observable_tags:
            if element.get_attribute("src"):
                if named:
                    urls.append(
                        {
                            "url": element.get_attribute("src"),
                            "name": find_first_texted_parent(element),
                        }
                    )
                else:
                    urls.append(element.get_attribute("src"))
            elif element.find_element(By.TAG_NAME, "source"):
                if named:
                    urls.append(
                        {
                            "url": element.find_element(
                                By.TAG_NAME, "source"
                            ).get_attribute("src"),
                            "name": find_first_texted_parent(element),
                        }
                    )
                else:
                    urls.append(
                        element.find_element(By.TAG_NAME, "source").get_attribute("src")
                    )

        return urls

    def filter_urls_by_name(self, urls, name):
        for url in urls:
            if url.get("name") == name:
                yield url

    def download_url_files(self, urls, download_dir="audio_files"):
        os.chdir("downloads")

        for url in urls:
            response = requests.get(url.get("url"), stream=True)  # stream=True для больших файлов

            local_filename = url.get("url").split("/")[-1].split("?")[0]

            if response.status_code == 200:
                os.makedirs(download_dir, exist_ok=True)
                local_filename = os.path.join(download_dir, local_filename)

                with open(local_filename, "wb") as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                print(f"Скачано: {local_filename}")
            else:
                print(f"Ошибка: {response.status_code}, url: {url.get('url')}")

            sleep(0.5)
