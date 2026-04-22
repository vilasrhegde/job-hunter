# 🎯 Job Hunter Agent

An intelligent job search agent that crawls the internet to find matching job openings at top product-based companies, generates a stunning interactive HTML report, and provides interview preparation kits.

## Features

- **Multi-source search** — Searches DuckDuckGo, LinkedIn, Naukri, Indeed, Instahyre, Wellfound
- **40+ target companies** — FAANG+, Tier-1 Product, Security/IAM, Indian Unicorns
- **Skill matching** — Ranks results by how many of your skills match the listing
- **Interview prep kits** — For each company: rounds, topics, resources
- **Beautiful HTML report** — Dark glassmorphism theme with search/filter, animations
- **Page enrichment** — Optionally scrapes job pages for detailed requirements

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run full search (all 40+ companies)
python main.py

# Quick mode (top 10 companies only)
python main.py --quick

# Search only Big Tech
python main.py --category "Big Tech"

# Search Security/IAM companies (domain match)
python main.py --category "Security"

# Enrich results with scraped requirements
python main.py --enrich

# Don't auto-open browser
python main.py --no-open
```

## Available Categories

| Category | Companies | Description |
|----------|-----------|-------------|
| `Big Tech` | Google, Microsoft, Amazon, Meta, Apple, Netflix | FAANG+ companies |
| `Tier-1 Product` | Atlassian, Salesforce, Adobe, Uber, Stripe, Databricks... | Top international product cos |
| `Security` | CrowdStrike, Palo Alto, Zscaler, CyberArk, Wiz, Snyk... | Security & IAM domain |
| `Indian Unicorn` | Flipkart, PhonePe, CRED, Razorpay, Swiggy, Zerodha... | Top Indian product startups |
| `Product` | Postman, BrowserStack, Gojek, Rubrik, Nutanix... | Other excellent product cos |

## Output

The agent generates an HTML report at `output/job_report.html` with:
- Summary statistics
- Company cards with ratings (Brand / Growth / WLB)
- Job listings with skill-match scores
- Direct links to career pages and specific listings
- Interview prep kits per company
- Client-side search and category filter

## Customization

Edit `config.py` to update:
- Your profile (skills, experience, target CTC)
- Target roles
- Search settings (delay, max results)

Edit `companies_db.py` to add/remove target companies.

## Architecture

```
job_hunter/
├── main.py              # Entry point + CLI
├── config.py            # Profile & settings
├── companies_db.py      # Company database
├── job_searcher.py      # Search engine (DDG + scraping)
├── report_builder.py    # HTML report generator
├── requirements.txt     # Dependencies
└── output/              # Generated reports
```

## Notes

- Rate limiting: The agent adds delays between searches to avoid being blocked
- The salary ranges are estimates based on market data — always verify with the company
- Run periodically to catch new openings
