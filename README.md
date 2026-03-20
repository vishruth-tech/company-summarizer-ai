# 🏢 Sales Brochure Generator AI

An LLM-powered pipeline that visits a company website, intelligently selects the most relevant pages, and generates a professional sales brochure — streamed in real time to your terminal.

---

## 🚀 Overview

Anyone can summarize a single webpage. This project goes further — it thinks like a researcher.

Given a company URL, it first asks the LLM to **decide which pages are worth reading** (About, Careers, Products, Culture) before fetching them. Then it synthesizes everything into a structured brochure targeted at customers, investors, and recruits.

This is a practical demonstration of **multi-step LLM reasoning** — using the model not just to generate, but to make decisions that shape what gets generated.

---

## 🧠 How It Works

```
Company name + URL entered
        ↓
Fetch all links from the landing page
        ↓
LLM decides which links are relevant (About, Careers, Products...)
        ↓
Fetch landing page + all relevant pages
        ↓
Combine all content into one structured prompt
        ↓
LLM streams a professional brochure in real time
        ↓
Printed to terminal as it generates
```

---

## ⚙️ Key Engineering Decisions

**Two-stage LLM pipeline** — The first LLM call is purely a decision-making call. It looks at every link on the page and returns a JSON list of only the relevant ones. This means the second call (brochure generation) gets clean, focused content instead of the entire website dumped in.

**Structured JSON output** — The link selection step uses `response_format: json_object` to force the model to return valid, parseable JSON every time. No brittle string parsing.

**Streaming output** — The brochure is streamed token by token to the terminal using Groq's streaming API. You see the brochure being written in real time instead of waiting for the full response.

**Smart scraping** — BeautifulSoup strips scripts, styles, nav, footer and header elements before any content reaches the LLM. Relative URLs are automatically converted to absolute using `urljoin`.

**Link deduplication** — All scraped links are deduplicated while preserving order, so the LLM doesn't see the same URL listed ten times.

**Content truncation** — Final prompt is capped at 5,000 characters to stay within model limits while still capturing the most important content from the top of each page.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| Groq API + llama-3.3-70b | Ultra-fast LLM inference |
| OpenAI SDK | API client (pointed at Groq) |
| BeautifulSoup4 | HTML parsing and link extraction |
| python-dotenv | Secure API key loading from .env |
| urljoin | Relative to absolute URL conversion |
| json | Parsing structured LLM responses |

---

## ▶️ Setup

**1. Get a free Groq API key** at [console.groq.com](https://console.groq.com)

**2. Create a `.env` file** in the project root:

```
GROQ_API_KEY=your_api_key_here
```

**3. Install dependencies:**

```bash
uv venv
.venv\Scripts\activate
uv pip install -r requirements.txt
```

---

## ▶️ Run

```bash
python app.py
```

```
Enter company name: Anthropic
Enter company website URL: https://anthropic.com
```

---

## 📌 Example Output

Input: `Anthropic` — `https://anthropic.com`

```
# Anthropic

## About Anthropic
Anthropic is an AI safety company founded in 2021, focused on building
reliable, interpretable, and steerable AI systems. The company is behind
Claude, one of the most capable and safest AI assistants available today.

## What We Do
Anthropic develops frontier AI models with a core focus on safety research.
Their work spans interpretability, alignment, and responsible deployment
of large language models at scale.

## Our Customers
Anthropic serves developers, enterprises, and researchers who need access
to powerful AI with strong safety guarantees through the Claude API.

## Culture & Values
- Safety-first approach to AI development
- Rigorous research culture
- Transparent communication with the broader AI community

## Careers
Anthropic is actively hiring across research, engineering, and policy.
They seek people who are excited about solving hard problems at the
frontier of AI safety and capabilities.
```

---

## 💡 What This Project Demonstrates

- Multi-step LLM pipeline design
- Using LLMs as decision-makers, not just generators
- Structured JSON output from LLM calls
- Real-time streaming responses to terminal
- Intelligent web scraping with noise removal
- Prompt engineering for professional document generation
- Secure API key management with .env

---

## 🔮 Future Improvements

- Export brochure as a PDF or HTML file
- Support multiple output tones (formal, startup, technical)
- Add a company comparison mode (two URLs side by side)
- Streamlit UI for non-technical users
- Cache results per company URL

---

## 📌 Notes

- Never commit your `.env` file — it is listed in `.gitignore`
- Works best on company websites with clear About / Careers / Product pages
- Some websites block scrapers — if a page fails it is skipped gracefully

---

## 👨‍💻 Author

Vishruth — built as part of learning practical LLM engineering.
Fourth project in a series exploring real-world LLM application patterns.