def open_url(url, headers=None):
    import requests
    try:
        response = requests.get(url, headers=headers) # Raise an error for bad responses
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None
    print(f"Opened URL: {response.url} with status code {response.status_code}")
    return response.text


def parse_html(html):
    from bs4 import BeautifulSoup
    return BeautifulSoup(html, "html.parser")


def find_all_tags(soup, tag_name):
    return soup.find_all(tag_name)