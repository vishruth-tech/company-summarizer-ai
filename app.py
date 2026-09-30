import os
import json
from dotenv import load_dotenv
from scraper import fetch_website_links, fetch_website_contents
from openai import OpenAI

load_dotenv()

# -----------------------------
# CONFIG
MODEL = "openai/gpt-oss-120b"
BASE_URL = "https://api.groq.com/openai/v1"

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set. Please add it to your .env file.")

client = OpenAI(base_url=BASE_URL, api_key=api_key)

# -----------------------------
# PROMPTS
# -----------------------------
link_system_prompt = """
You are provided with a list of links found on a webpage.
You are able to decide which of the links would be most relevant to include in a brochure about the company,
such as links to an About page, or a Company page, or Careers/Jobs pages.
You should respond in JSON as in this example:

{
    "links": [
        {"type": "about page", "url": "https://full.url/goes/here/about"},
        {"type": "careers page", "url": "https://another.full.url/careers"}
    ]
}
"""

brochure_system_prompt = """
You are an assistant that analyzes the contents of several relevant pages from a company website
and creates a short brochure about the company for prospective customers, investors and recruits.
Respond in markdown without code blocks.
Include details of company culture, customers and careers/jobs if you have the information.
"""

# -----------------------------
# LINK SELECTION
# -----------------------------
def get_links_user_prompt(url):
    user_prompt = f"""
Here is the list of links on the website {url} -
Please decide which of these are relevant web links for a brochure about the company,
respond with the full https URL in JSON format.
Do not include Terms of Service, Privacy, email links.

Links (some might be relative links):

"""
    links = fetch_website_links(url)
    user_prompt += "\n".join(links)
    return user_prompt


def select_relevant_links(url):
    print(f"🔍 Selecting relevant links from {url}...")
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": link_system_prompt},
            {"role": "user", "content": get_links_user_prompt(url)}
        ],
        response_format={"type": "json_object"}
    )
    result = response.choices[0].message.content
    links = json.loads(result)
    print(f"✅ Found {len(links['links'])} relevant links")
    return links


# -----------------------------
# CONTENT FETCHING
# -----------------------------
def fetch_all_content(url):
    print("🌐 Fetching landing page...")
    contents = fetch_website_contents(url)

    relevant_links = select_relevant_links(url)

    result = f"## Landing Page:\n\n{contents}\n## Relevant Pages:\n"

    for link in relevant_links["links"]:
        print(f"📄 Fetching {link['type']}: {link['url']}")
        try:
            result += f"\n\n### {link['type']}\n"
            result += fetch_website_contents(link["url"])
        except Exception as e:
            print(f"⚠️  Could not fetch {link['url']}: {e}")

    return result


# -----------------------------
# BROCHURE GENERATION
# -----------------------------
def get_brochure_user_prompt(company_name, url):
    user_prompt = f"""
You are looking at a company called: {company_name}
Here are the contents of its landing page and other relevant pages;
use this information to build a short brochure of the company in markdown without code blocks.

"""
    user_prompt += fetch_all_content(url)
    user_prompt = user_prompt[:25_000]  # Allow up to 25,000 characters for rich multi-page context
    return user_prompt


def stream_brochure(company_name, url):
    print("\n✍️  Generating brochure...\n")
    print("=" * 60)

    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": brochure_system_prompt},
            {"role": "user", "content": get_brochure_user_prompt(company_name, url)}
        ],
        stream=True
    )

    for chunk in stream:
        print(chunk.choices[0].delta.content or "", end="", flush=True)

    print("\n" + "=" * 60)


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":
    company_name = input("Enter company name: ").strip()
    url = input("Enter company website URL: ").strip()

    stream_brochure(company_name, url)