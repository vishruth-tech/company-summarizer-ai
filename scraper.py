import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def fetch_website_contents(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unwanted elements
    for tag in soup(["script", "style", "noscript", "nav", "footer", "header"]):
        tag.extract()

    # Remove Wikipedia-specific noise
    for section in soup.find_all("div", {"class": ["reflist", "mw-references-wrap"]}):
        section.extract()

    text = soup.get_text(separator=" ", strip=True)
    return text


def fetch_website_links(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    links = []
    for tag in soup.find_all("a", href=True):
        href = tag["href"].strip()

        # Skip empty, anchor, mailto, tel links
        if not href or href.startswith("#") or href.startswith("mailto:") or href.startswith("tel:"):
            continue

        # Convert relative links to absolute
        full_url = urljoin(url, href)

        # Only keep http/https links
        if full_url.startswith("http"):
            links.append(full_url)

    # Deduplicate while preserving order
    seen = set()
    unique_links = []
    for link in links:
        if link not in seen:
            seen.add(link)
            unique_links.append(link)

    return unique_links