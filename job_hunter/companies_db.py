"""
Job Hunter Agent — Company Database
=====================================
Curated list of top product-based companies with metadata.
Each entry includes career URL, salary range, brand rating,
interview details, and relevant search keywords.

Ratings are 1-5:
  brand  — market reputation & resume value
  growth — learning & career growth potential
  wlb    — work-life balance
"""

COMPANIES = [
    # ╔═══════════════════════════════════════════════════════════╗
    # ║  FAANG+ / BIG TECH                                      ║
    # ╚═══════════════════════════════════════════════════════════╝
    {
        "name": "Google",
        "category": "Big Tech",
        "career_url": "https://careers.google.com/jobs/results/?q=software%20engineer&location=India",
        "salary_range": "45-100+ LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Online Assessment", "Phone Screen", "4-5 Onsite (Coding + System Design + Behavioral)"],
        "key_topics": ["DSA (LeetCode Hard)", "System Design", "Distributed Systems", "Behavioral (Googleyness)"],
        "prep_resources": [
            "https://leetcode.com/company/google/",
            "https://www.techinterviewhandbook.org/",
        ],
        "search_keywords": ["software engineer", "backend engineer", "platform engineer", "security engineer"],
    },
    {
        "name": "Microsoft",
        "category": "Big Tech",
        "career_url": "https://careers.microsoft.com/us/en/search-results?keywords=software%20engineer&location=India",
        "salary_range": "40-85 LPA",
        "brand": 5, "growth": 5, "wlb": 5,
        "interview_rounds": ["Phone Screen", "4 Onsite (Coding + System Design + Behavioral)"],
        "key_topics": ["DSA (LeetCode Medium-Hard)", "System Design", "OOP", "Behavioral"],
        "prep_resources": [
            "https://leetcode.com/company/microsoft/",
        ],
        "search_keywords": ["software engineer", "backend engineer", "security engineer", "senior SWE"],
    },
    {
        "name": "Amazon",
        "category": "Big Tech",
        "career_url": "https://www.amazon.jobs/en/search?base_query=software+engineer&loc_query=India",
        "salary_range": "40-80 LPA",
        "brand": 5, "growth": 5, "wlb": 3,
        "interview_rounds": ["Online Assessment", "Phone Screen", "4-5 Loop (Coding + System Design + LP)"],
        "key_topics": ["DSA", "System Design", "Leadership Principles (14 LPs)", "Behavioral"],
        "prep_resources": [
            "https://leetcode.com/company/amazon/",
            "https://www.amazon.jobs/en/principles",
        ],
        "search_keywords": ["SDE", "software engineer", "backend engineer", "systems engineer"],
    },
    {
        "name": "Meta",
        "category": "Big Tech",
        "career_url": "https://www.metacareers.com/jobs?q=software%20engineer&is_leadership=0&teams[0]=Software%20Engineering",
        "salary_range": "50-100+ LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen (Coding)", "2 Coding + 1 System Design + 1 Behavioral"],
        "key_topics": ["DSA (LeetCode Medium-Hard)", "System Design", "Behavioral", "Product Sense"],
        "prep_resources": [
            "https://leetcode.com/company/facebook/",
        ],
        "search_keywords": ["software engineer", "backend engineer", "infrastructure engineer"],
    },
    {
        "name": "Apple",
        "category": "Big Tech",
        "career_url": "https://jobs.apple.com/en-in/search?location=india-IND&team=software-and-services-SFTWR-Mail",
        "salary_range": "45-90 LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "4-6 Onsite Rounds (Coding, System Design, Domain, Behavioral)"],
        "key_topics": ["DSA", "System Design", "Domain Knowledge", "OS Internals", "Behavioral"],
        "prep_resources": [
            "https://leetcode.com/company/apple/",
        ],
        "search_keywords": ["software engineer", "backend engineer", "security engineer"],
    },
    {
        "name": "Netflix",
        "category": "Big Tech",
        "career_url": "https://jobs.netflix.com/search?q=engineer",
        "salary_range": "60-120+ LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Recruiter Call", "Technical Phone Screen", "3-4 Onsite (Coding + System Design)"],
        "key_topics": ["System Design (Advanced)", "DSA", "Culture Fit", "Domain Expertise"],
        "prep_resources": [
            "https://jobs.netflix.com/culture",
        ],
        "search_keywords": ["senior software engineer", "backend engineer", "platform engineer"],
    },

    # ╔═══════════════════════════════════════════════════════════╗
    # ║  TIER-1 PRODUCT COMPANIES                                ║
    # ╚═══════════════════════════════════════════════════════════╝
    {
        "name": "Atlassian",
        "category": "Tier-1 Product",
        "career_url": "https://www.atlassian.com/company/careers/all-jobs?team=Engineering&location=India",
        "salary_range": "45-80 LPA",
        "brand": 5, "growth": 5, "wlb": 5,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Values Interview"],
        "key_topics": ["DSA", "System Design", "Atlassian Values", "Behavioral"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer", "backend engineer"],
    },
    {
        "name": "Salesforce",
        "category": "Tier-1 Product",
        "career_url": "https://careers.salesforce.com/en/jobs/?search=engineer&country=India",
        "salary_range": "40-75 LPA",
        "brand": 5, "growth": 4, "wlb": 5,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Behavioral"],
        "key_topics": ["DSA", "System Design", "OOP", "Cloud Architecture"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior MTS", "member of technical staff"],
    },
    {
        "name": "Adobe",
        "category": "Tier-1 Product",
        "career_url": "https://careers.adobe.com/us/en/search-results?keywords=engineer&s=1&rk=l-india",
        "salary_range": "40-70 LPA",
        "brand": 5, "growth": 4, "wlb": 5,
        "interview_rounds": ["Online Assessment", "2 Technical + 1 Hiring Manager"],
        "key_topics": ["DSA", "System Design", "Problem Solving", "CS Fundamentals"],
        "prep_resources": [],
        "search_keywords": ["computer scientist", "software engineer", "senior engineer"],
    },
    {
        "name": "Uber",
        "category": "Tier-1 Product",
        "career_url": "https://www.uber.com/us/en/careers/list/?query=engineer&location=IND-Bangalore",
        "salary_range": "45-85 LPA",
        "brand": 5, "growth": 5, "wlb": 3,
        "interview_rounds": ["Phone Screen", "Coding x2", "System Design", "Behavioral"],
        "key_topics": ["DSA", "System Design (Real-time)", "Distributed Systems", "Concurrency"],
        "prep_resources": [
            "https://leetcode.com/company/uber/",
        ],
        "search_keywords": ["software engineer", "backend engineer", "senior engineer"],
    },
    {
        "name": "LinkedIn",
        "category": "Tier-1 Product",
        "career_url": "https://careers.linkedin.com/search?keywords=engineer&location=India",
        "salary_range": "45-80 LPA",
        "brand": 5, "growth": 5, "wlb": 5,
        "interview_rounds": ["Phone Screen", "Coding x2", "System Design", "Behavioral"],
        "key_topics": ["DSA", "System Design", "Distributed Systems", "Behavioral"],
        "prep_resources": [
            "https://leetcode.com/company/linkedin/",
        ],
        "search_keywords": ["software engineer", "senior SWE", "backend engineer"],
    },
    {
        "name": "Stripe",
        "category": "Tier-1 Product",
        "career_url": "https://stripe.com/jobs/search?office_locations=Asia+Pacific--Bengaluru",
        "salary_range": "50-90 LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Recruiter Call", "Bug Squash / Coding", "System Design", "Integration Coding", "Manager Call"],
        "key_topics": ["Debugging", "API Design", "System Design", "Payments/Fintech", "Practical Coding"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "infrastructure engineer"],
    },
    {
        "name": "Intuit",
        "category": "Tier-1 Product",
        "career_url": "https://jobs.intuit.com/search-jobs?orgIds=27595&kt=1&alp=India",
        "salary_range": "40-70 LPA",
        "brand": 4, "growth": 4, "wlb": 5,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Craft Demo", "Behavioral"],
        "key_topics": ["DSA", "System Design", "Craft (show past work)", "Behavioral"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior software engineer", "staff engineer"],
    },
    {
        "name": "Databricks",
        "category": "Tier-1 Product",
        "career_url": "https://www.databricks.com/company/careers/open-positions?department=Engineering&location=India",
        "salary_range": "50-95 LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Recruiter Call", "Technical Phone Screen", "Onsite (Coding + System Design + Behavioral)"],
        "key_topics": ["DSA", "System Design", "Distributed Systems", "Data Engineering", "Spark"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "platform engineer"],
    },
    {
        "name": "Snowflake",
        "category": "Tier-1 Product",
        "career_url": "https://careers.snowflake.com/us/en/search-results?keywords=engineer",
        "salary_range": "45-85 LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding x2", "System Design", "Behavioral"],
        "key_topics": ["DSA", "System Design", "Database Internals", "Distributed Systems"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior software engineer"],
    },
    {
        "name": "Confluent",
        "category": "Tier-1 Product",
        "career_url": "https://careers.confluent.io/search/engineering/jobs?q=engineer",
        "salary_range": "45-80 LPA",
        "brand": 4, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Behavioral"],
        "key_topics": ["Kafka Deep Dive", "Distributed Systems", "System Design", "DSA"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer", "backend engineer"],
    },
    {
        "name": "MongoDB",
        "category": "Tier-1 Product",
        "career_url": "https://www.mongodb.com/company/careers/teams/engineering",
        "salary_range": "40-75 LPA",
        "brand": 4, "growth": 4, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Tech Deep Dive"],
        "key_topics": ["DSA", "Database Internals", "System Design", "Distributed Systems"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer"],
    },
    {
        "name": "Cloudflare",
        "category": "Tier-1 Product",
        "career_url": "https://www.cloudflare.com/careers/jobs/?department=Engineering",
        "salary_range": "40-75 LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Networking Deep Dive"],
        "key_topics": ["Networking (DNS, HTTP, TCP)", "System Design", "Security", "DSA"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "systems engineer", "security engineer"],
    },
    {
        "name": "Twilio",
        "category": "Tier-1 Product",
        "career_url": "https://www.twilio.com/en-us/company/jobs?department=Engineering",
        "salary_range": "40-70 LPA",
        "brand": 4, "growth": 4, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Behavioral"],
        "key_topics": ["API Design", "System Design", "DSA", "Communication Systems"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer"],
    },
    {
        "name": "Elastic",
        "category": "Tier-1 Product",
        "career_url": "https://www.elastic.co/careers?department=Engineering&location=India",
        "salary_range": "40-70 LPA",
        "brand": 4, "growth": 4, "wlb": 5,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Behavioral"],
        "key_topics": ["Search & Indexing", "Distributed Systems", "System Design", "DSA"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer"],
    },

    # ╔═══════════════════════════════════════════════════════════╗
    # ║  SECURITY / IAM COMPANIES  (Domain match)               ║
    # ╚═══════════════════════════════════════════════════════════╝
    {
        "name": "CrowdStrike",
        "category": "Security",
        "career_url": "https://www.crowdstrike.com/careers/job-listings/?location=India",
        "salary_range": "40-75 LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Security Domain", "Behavioral"],
        "key_topics": ["Security Fundamentals", "System Design", "DSA", "Threat Detection", "Cloud Security"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "security engineer", "cloud engineer"],
    },
    {
        "name": "Palo Alto Networks",
        "category": "Security",
        "career_url": "https://jobs.paloaltonetworks.com/en/jobs/?search=engineer&location=India",
        "salary_range": "40-75 LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Security Domain"],
        "key_topics": ["Network Security", "System Design", "DSA", "Firewalls", "Cloud Security"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "security engineer"],
    },
    {
        "name": "Zscaler",
        "category": "Security",
        "career_url": "https://www.zscaler.com/careers/job-search?search=engineer&location=India",
        "salary_range": "35-65 LPA",
        "brand": 4, "growth": 4, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Domain"],
        "key_topics": ["Zero Trust Security", "Networking", "System Design", "DSA"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer", "security engineer"],
    },
    {
        "name": "CyberArk",
        "category": "Security",
        "career_url": "https://www.cyberark.com/company/careers/open-positions/?location=India",
        "salary_range": "35-60 LPA",
        "brand": 4, "growth": 4, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "IAM Domain"],
        "key_topics": ["IAM", "Privileged Access", "System Design", "DSA", "Security"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer", "IAM engineer"],
    },
    {
        "name": "SailPoint",
        "category": "Security",
        "career_url": "https://sailpoint.wd1.myworkdayjobs.com/SailPoint/jobs?locations=India",
        "salary_range": "35-60 LPA",
        "brand": 4, "growth": 4, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "IAM Domain"],
        "key_topics": ["Identity Governance", "IAM", "System Design", "DSA", "Cloud"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer", "identity engineer"],
    },
    {
        "name": "Snyk",
        "category": "Security",
        "career_url": "https://snyk.io/careers/open-positions/",
        "salary_range": "40-70 LPA",
        "brand": 4, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Behavioral"],
        "key_topics": ["DevSecOps", "Application Security", "System Design", "DSA"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "security engineer"],
    },
    {
        "name": "Wiz",
        "category": "Security",
        "career_url": "https://www.wiz.io/careers#open-positions",
        "salary_range": "45-80 LPA",
        "brand": 5, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Cloud Security Domain"],
        "key_topics": ["Cloud Security", "System Design", "DSA", "AWS/GCP/Azure"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "security engineer"],
    },

    # ╔═══════════════════════════════════════════════════════════╗
    # ║  INDIAN UNICORNS / TOP STARTUPS                          ║
    # ╚═══════════════════════════════════════════════════════════╝
    {
        "name": "Flipkart",
        "category": "Indian Unicorn",
        "career_url": "https://www.flipkartcareers.com/#!/joblist",
        "salary_range": "40-75 LPA",
        "brand": 5, "growth": 5, "wlb": 3,
        "interview_rounds": ["Online Assessment", "Machine Coding", "Problem Solving x2", "System Design", "HM"],
        "key_topics": ["DSA", "Machine Coding", "System Design", "LLD", "HLD"],
        "prep_resources": [
            "https://leetcode.com/company/flipkart/",
        ],
        "search_keywords": ["SDE", "software engineer", "backend engineer"],
    },
    {
        "name": "PhonePe",
        "category": "Indian Unicorn",
        "career_url": "https://www.phonepe.com/careers/",
        "salary_range": "40-70 LPA",
        "brand": 4, "growth": 5, "wlb": 3,
        "interview_rounds": ["DSA Round", "Machine Coding", "System Design", "HM"],
        "key_topics": ["DSA", "Machine Coding (Java/Python)", "System Design", "Payments Domain"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "SDE"],
    },
    {
        "name": "Razorpay",
        "category": "Indian Unicorn",
        "career_url": "https://razorpay.com/jobs/",
        "salary_range": "35-65 LPA",
        "brand": 4, "growth": 5, "wlb": 4,
        "interview_rounds": ["Coding", "System Design", "Cultural Fit", "HM"],
        "key_topics": ["DSA", "System Design", "Fintech", "API Design"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "SDE"],
    },
    {
        "name": "CRED",
        "category": "Indian Unicorn",
        "career_url": "https://careers.cred.club/openings",
        "salary_range": "40-70 LPA",
        "brand": 5, "growth": 5, "wlb": 3,
        "interview_rounds": ["Coding", "Machine Coding", "System Design", "HM + Culture"],
        "key_topics": ["DSA", "Machine Coding", "System Design", "Clean Code"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer"],
    },
    {
        "name": "Swiggy",
        "category": "Indian Unicorn",
        "career_url": "https://careers.swiggy.com/#/",
        "salary_range": "35-65 LPA",
        "brand": 4, "growth": 4, "wlb": 3,
        "interview_rounds": ["DSA", "Machine Coding", "System Design", "HM"],
        "key_topics": ["DSA", "Machine Coding", "System Design", "LLD"],
        "prep_resources": [],
        "search_keywords": ["SDE", "software engineer", "backend engineer"],
    },
    {
        "name": "Zerodha",
        "category": "Indian Unicorn",
        "career_url": "https://zerodha.com/careers/",
        "salary_range": "35-60 LPA",
        "brand": 5, "growth": 4, "wlb": 5,
        "interview_rounds": ["Take-home Assignment", "Technical Discussion", "Culture Fit"],
        "key_topics": ["System Design", "Performance Engineering", "Trading Systems", "Go/Python"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "platform engineer"],
    },
    {
        "name": "Dream11",
        "category": "Indian Unicorn",
        "career_url": "https://www.dreamsports.group/careers",
        "salary_range": "40-70 LPA",
        "brand": 4, "growth": 4, "wlb": 4,
        "interview_rounds": ["Coding", "System Design", "HM", "Culture Fit"],
        "key_topics": ["DSA", "System Design", "High Throughput Systems", "Real-time"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "SDE"],
    },
    {
        "name": "Groww",
        "category": "Indian Unicorn",
        "career_url": "https://groww.in/careers",
        "salary_range": "35-65 LPA",
        "brand": 4, "growth": 5, "wlb": 3,
        "interview_rounds": ["Coding", "System Design", "HM"],
        "key_topics": ["DSA", "System Design", "Fintech", "Distributed Systems"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer"],
    },
    {
        "name": "Meesho",
        "category": "Indian Unicorn",
        "career_url": "https://meesho.io/careers",
        "salary_range": "35-60 LPA",
        "brand": 4, "growth": 4, "wlb": 3,
        "interview_rounds": ["Coding", "Machine Coding", "System Design", "HM"],
        "key_topics": ["DSA", "Machine Coding", "System Design (Scale)", "LLD"],
        "prep_resources": [],
        "search_keywords": ["SDE", "software engineer", "backend engineer"],
    },

    # ╔═══════════════════════════════════════════════════════════╗
    # ║  OTHER EXCELLENT PRODUCT COMPANIES                       ║
    # ╚═══════════════════════════════════════════════════════════╝
    {
        "name": "Postman",
        "category": "Product",
        "career_url": "https://www.postman.com/company/careers/open-positions/",
        "salary_range": "35-65 LPA",
        "brand": 4, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Behavioral"],
        "key_topics": ["API Design", "System Design", "DSA", "Developer Tools"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer"],
    },
    {
        "name": "BrowserStack",
        "category": "Product",
        "career_url": "https://www.browserstack.com/careers",
        "salary_range": "35-60 LPA",
        "brand": 4, "growth": 5, "wlb": 4,
        "interview_rounds": ["Coding", "System Design", "HM"],
        "key_topics": ["DSA", "System Design", "Testing Infrastructure", "DevOps"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer"],
    },
    {
        "name": "Freshworks",
        "category": "Product",
        "career_url": "https://careers.freshworks.com/jobs",
        "salary_range": "30-55 LPA",
        "brand": 4, "growth": 4, "wlb": 4,
        "interview_rounds": ["Coding", "System Design", "Behavioral", "HM"],
        "key_topics": ["DSA", "System Design", "SaaS", "Multi-tenancy"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer"],
    },
    {
        "name": "Nutanix",
        "category": "Product",
        "career_url": "https://www.nutanix.com/careers",
        "salary_range": "35-65 LPA",
        "brand": 4, "growth": 4, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding x2", "System Design", "HM"],
        "key_topics": ["DSA", "System Design", "Distributed Storage", "Virtualization"],
        "prep_resources": [],
        "search_keywords": ["MTS", "software engineer", "senior engineer"],
    },
    {
        "name": "Sprinklr",
        "category": "Product",
        "career_url": "https://www.sprinklr.com/careers/",
        "salary_range": "35-60 LPA",
        "brand": 4, "growth": 4, "wlb": 3,
        "interview_rounds": ["Coding x2", "System Design", "HM"],
        "key_topics": ["DSA", "System Design", "Data Processing", "SaaS"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer"],
    },
    {
        "name": "Gojek",
        "category": "Product",
        "career_url": "https://www.gojek.io/careers",
        "salary_range": "40-70 LPA",
        "brand": 4, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Pair Programming", "System Design", "Behavioral"],
        "key_topics": ["DSA", "System Design", "Pair Programming", "Clean Code"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "senior engineer"],
    },
    {
        "name": "ThoughtSpot",
        "category": "Product",
        "career_url": "https://www.thoughtspot.com/careers",
        "salary_range": "40-70 LPA",
        "brand": 4, "growth": 5, "wlb": 4,
        "interview_rounds": ["Coding", "System Design", "Domain", "HM"],
        "key_topics": ["DSA", "System Design", "Database Internals", "Analytics"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer"],
    },
    {
        "name": "Rubrik",
        "category": "Product",
        "career_url": "https://www.rubrik.com/company/careers",
        "salary_range": "40-75 LPA",
        "brand": 4, "growth": 5, "wlb": 4,
        "interview_rounds": ["Phone Screen", "Coding x2", "System Design", "Behavioral"],
        "key_topics": ["DSA", "System Design", "Distributed Systems", "Data Protection"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "backend engineer", "senior engineer"],
    },
    {
        "name": "ServiceNow",
        "category": "Tier-1 Product",
        "career_url": "https://careers.servicenow.com/en/jobs/?search=engineer&location=India",
        "salary_range": "35-65 LPA",
        "brand": 4, "growth": 4, "wlb": 5,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "Behavioral"],
        "key_topics": ["DSA", "System Design", "Workflow Automation", "SaaS"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer", "staff engineer"],
    },
    {
        "name": "Oracle",
        "category": "Tier-1 Product",
        "career_url": "https://careers.oracle.com/jobs/#en/sites/jobsearch/requisitions?keyword=software+engineer&lastSelectedFacet=LOCATIONS&selectedLocationsFacet=300000000149325",
        "salary_range": "30-60 LPA",
        "brand": 4, "growth": 3, "wlb": 5,
        "interview_rounds": ["Online Assessment", "Technical x2-3", "HM"],
        "key_topics": ["DSA", "System Design", "Database", "OOP", "Java"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior engineer", "member of technical staff"],
    },
    {
        "name": "VMware (Broadcom)",
        "category": "Tier-1 Product",
        "career_url": "https://jobs.broadcom.com/search?q=engineer&location=India",
        "salary_range": "35-60 LPA",
        "brand": 4, "growth": 3, "wlb": 5,
        "interview_rounds": ["Phone Screen", "Coding", "System Design", "HM"],
        "key_topics": ["DSA", "System Design", "Virtualization", "Cloud Native"],
        "prep_resources": [],
        "search_keywords": ["software engineer", "senior MTS", "staff engineer"],
    },
]


def get_companies_by_category(category: str = None):
    """Return companies, optionally filtered by category."""
    if category:
        return [c for c in COMPANIES if c["category"].lower() == category.lower()]
    return COMPANIES


def get_all_categories():
    """Return unique company categories."""
    return sorted(set(c["category"] for c in COMPANIES))

COMPANIES.append({'name': 'Check Point', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Harmony SASE', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'SentinelOne', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Ent', 'Prov', 'SSO', 'WF', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Netskope', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Ent', 'Prov', 'WF', 'CASB', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Trellix', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['EDR', 'SDR SSO', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Tenable', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Ent', 'Prov', 'WF', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Trend Micro', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Ent', 'Prov', 'WF', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Proofpoint', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Protection Server', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Mimecast', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Prov', 'WF', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Rapid7', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['InsightVM', 'InsightAppSec', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Skyhigh Security', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Orca Security', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Sophos', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Forcepoint', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Lookout', 'category': 'Security', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Okta', 'category': 'Identity', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['OIG WF', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'OneLogin', 'category': 'Identity', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'JumpCloud', 'category': 'Identity', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'KeyCloak', 'category': 'Identity', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Nametag', 'category': 'Identity', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'AWS', 'category': 'Cloud', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Amazon Web Services', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Google Cloud Platform', 'category': 'Cloud', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['GCP', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Microsoft Azure', 'category': 'Cloud', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Oracle Cloud Infrastructure', 'category': 'Cloud', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['OCI', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'IBM Cloud', 'category': 'Cloud', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['SSO', 'WF', 'NS1', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Splunk', 'category': 'Data/SIEM', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Cloud', 'Ent', 'ES', 'UL', 'WF', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Datadog', 'category': 'Observability', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Fivetran', 'category': 'Data', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Alteryx', 'category': 'Data', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'CloudBeaver', 'category': 'Data', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'SAP', 'category': 'ERP/HCM', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['S/4HANA', 'BTP', 'Concur', 'Analytics Cloud', 'SuccessFactors', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Workday', 'category': 'ERP/HCM', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Financials', 'HCM', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'UKG', 'category': 'HCM', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Pro', 'Ent', 'Prov', 'WF', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'ADP', 'category': 'HCM', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Rippling', 'category': 'HCM', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Greenhouse', 'category': 'HCM/ATS', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Workato', 'category': 'Integration', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Mulesoft', 'category': 'Integration', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Informatica', 'category': 'Integration', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'GitHub', 'category': 'DevOps', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'GitLab', 'category': 'DevOps', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Hashicorp', 'category': 'DevOps', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Vault', 'Cloud', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Artifactory', 'category': 'DevOps', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Gearset', 'category': 'DevOps', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Chef', 'category': 'DevOps', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Microsoft O365', 'category': 'Productivity', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Workspace', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Google Workspace', 'category': 'Productivity', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Gemini', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Slack', 'category': 'Collaboration', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Ent', 'Prov', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Zoom', 'category': 'Collaboration', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'LucidChart', 'category': 'Design', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Ent', 'WF', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Smartsheet', 'category': 'Project Mgmt', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Asana', 'category': 'Project Mgmt', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Figma', 'category': 'Design', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Miro', 'category': 'Design', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Hubspot', 'category': 'CRM', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Zendesk', 'category': 'CX', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Zoho', 'category': 'Business Suite', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Toast', 'category': 'Fintech', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'OpenAI', 'category': 'AI', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'Anthropic', 'category': 'AI', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})

COMPANIES.append({'name': 'NVIDIA', 'category': 'AI/Hardware', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['Omniverse', 'senior engineer', 'software engineer'], 'active': False})

COMPANIES.append({'name': 'Verizon Private Network', 'category': 'Telco', 'career_url': '', 'salary_range': 'Market Standard', 'brand': 4, 'growth': 4, 'wlb': 4, 'interview_rounds': [], 'key_topics': [], 'prep_resources': [], 'search_keywords': ['senior engineer', 'backend'], 'active': False})
