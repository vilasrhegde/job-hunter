"""
Job Hunter Agent — Configuration
=================================
User profile, target roles, search settings, and preferences.
"""

PROFILE = {
    "name": "Vilas Hegde",
    "current_role": "Senior Application Engineer",
    "current_company": "Okta",
    "experience_years": 3,
    "current_ctc_lpa": 50,
    "min_target_ctc_lpa": 45,
    "skills": {
        "core": [
            "Python", "Backend Engineering", "System Design",
            "Distributed Systems", "Architecture",
        ],
        "domain": [
            "Security", "Identity and Access Management (IAM)",
            "Third-party Integration", "Automations", "Workflows",
        ],
        "data_infra": ["Redis", "Kafka"],
        "ai_ml": ["GenAI", "RAG", "Machine Learning"],
        "devops": ["GitHub", "CircleCI", "CI/CD"],
        "leadership": ["Team Leading", "Mentoring"],
        "networking": ["Networking", "TCP/IP", "DNS", "HTTP"],
    },
    "all_skills_flat": [
        "Python", "Backend Engineering", "System Design", "Distributed Systems",
        "Architecture", "Security", "IAM", "Identity", "Access Management",
        "Third-party Integration", "Automations", "Workflows",
        "Redis", "Kafka", "GenAI", "RAG", "Machine Learning",
        "GitHub", "CircleCI", "CI/CD", "Team Leading",
        "Networking", "Docker", "Kubernetes", "AWS", "GCP", "Azure",
    ],
    "target_roles": [
        "Senior Software Engineer",
        "Senior Backend Engineer",
        "Staff Software Engineer",
        "Staff Engineer",
        "Senior Platform Engineer",
        "Senior Security Engineer",
        "Senior Infrastructure Engineer",
        "Application Architect",
        "Engineering Lead",
        "Technical Lead",
        "Engineering Manager",
        "Senior Product Engineer",
        "ML Engineer",
        "GenAI Engineer",
        "AI Engineer",
        "Senior DevOps Engineer",
        "Software Engineer III",
        "SDE 3",
        "SDE III",
        "SDE-3",
        "Backend Architect",
    ],
    "locations": ["Bangalore", "Bengaluru", "Hyderabad", "Pune", "Remote", "India"],
}

# ── Search tuning ───────────────────────────────────────────────
SEARCH_CONFIG = {
    "max_results_per_query": 5,
    "search_delay_seconds": 0.1,        # Minimal delay for maximum speed
    "request_timeout_seconds": 5,
    "max_concurrent_scrapes": 10,
    "job_boards": [
        {"name": "LinkedIn",   "site": "linkedin.com/jobs"},
        {"name": "Naukri",     "site": "naukri.com"}
    ],
}

# ── Output ──────────────────────────────────────────────────────
OUTPUT_DIR = "output"
REPORT_FILENAME = "job_report.html"

PROFILE['all_skills_flat'] = ['Python', 'Backend Engineering', 'System Design', 'Distributed Systems', 'Architecture', 'Security', 'IAM', 'Identity', 'Access Management', 'Third-party Integration', 'Automations', 'Workflows', 'Redis', 'Kafka', 'GenAI', 'RAG', 'Machine Learning', 'GitHub', 'CircleCI', 'CI/CD', 'Team Leading', 'Networking', 'Docker', 'Kubernetes', 'AWS', 'GCP', 'Azure']
PROFILE['min_target_ctc_lpa'] = 20
