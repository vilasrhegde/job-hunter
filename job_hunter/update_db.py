import sys
import json

from companies_db import COMPANIES

new_entries = [
    ("Check Point", "Security", "Harmony SASE"),
    ("Crowdstrike", "Security", "Falcon, Ent, Prov"),
    ("SentinelOne", "Security", "Ent, Prov, SSO, WF"),
    ("Zscaler", "Security", "Zero Trust Exchange, WF"),
    ("Netskope", "Security", "Ent, Prov, WF, CASB"),
    ("Trellix", "Security", "EDR, SDR SSO"),
    ("Palo Alto Networks", "Security", ""),
    ("Tenable", "Security", "Ent, Prov, WF"),
    ("Trend Micro", "Security", "Ent, Prov, WF"),
    ("Proofpoint", "Security", "Protection Server"),
    ("Mimecast", "Security", "Prov, WF"),
    ("Rapid7", "Security", "InsightVM, InsightAppSec"),
    ("Skyhigh Security", "Security", ""),
    ("Wiz", "Security", ""),
    ("Orca Security", "Security", ""),
    ("Sophos", "Security", ""),
    ("Forcepoint", "Security", ""),
    ("Lookout", "Security", ""),
    ("Okta", "Identity", "OIG WF"),
    ("OneLogin", "Identity", ""),
    ("JumpCloud", "Identity", ""),
    ("KeyCloak", "Identity", ""),
    ("Nametag", "Identity", ""),
    ("AWS", "Cloud", "Amazon Web Services"),
    ("Google Cloud Platform", "Cloud", "GCP"),
    ("Microsoft Azure", "Cloud", ""),
    ("Oracle Cloud Infrastructure", "Cloud", "OCI"),
    ("IBM Cloud", "Cloud", "SSO, WF, NS1"),
    ("Snowflake", "Data", "Ent, Prov, WF"),
    ("Databricks", "Data", "WF"),
    ("Splunk", "Data/SIEM", "Cloud, Ent, ES, UL, WF"),
    ("Datadog", "Observability", ""),
    ("Fivetran", "Data", ""),
    ("Alteryx", "Data", ""),
    ("Thoughtspot", "Data", ""),
    ("CloudBeaver", "Data", ""),
    ("SAP", "ERP/HCM", "S/4HANA, BTP, Concur, Analytics Cloud, SuccessFactors"),
    ("Oracle", "ERP/HCM", "HCM, IAM, NetSuite, Fusion, PeopleSoft"),
    ("Workday", "ERP/HCM", "Financials, HCM"),
    ("ServiceNow", "ERP/ITSM", "SPM"),
    ("UKG", "HCM", "Pro, Ent, Prov, WF"),
    ("ADP", "HCM", ""),
    ("Rippling", "HCM", ""),
    ("Greenhouse", "HCM/ATS", ""),
    ("Workato", "Integration", ""),
    ("Mulesoft", "Integration", ""),
    ("Informatica", "Integration", ""),
    ("GitHub", "DevOps", ""),
    ("GitLab", "DevOps", ""),
    ("Hashicorp", "DevOps", "Vault, Cloud"),
    ("Artifactory", "DevOps", ""),
    ("Gearset", "DevOps", ""),
    ("Chef", "DevOps", ""),
    ("Microsoft O365", "Productivity", "Workspace"),
    ("Google Workspace", "Productivity", "Gemini"),
    ("Slack", "Collaboration", "Ent, Prov"),
    ("Zoom", "Collaboration", ""),
    ("LucidChart", "Design", "Ent, WF"),
    ("Smartsheet", "Project Mgmt", ""),
    ("Asana", "Project Mgmt", ""),
    ("Figma", "Design", ""),
    ("Miro", "Design", ""),
    ("Salesforce", "CRM", "Tableau, Slack"),
    ("Hubspot", "CRM", ""),
    ("Zendesk", "CX", ""),
    ("Zoho", "Business Suite", ""),
    ("Stripe", "Fintech", ""),
    ("Toast", "Fintech", ""),
    ("OpenAI", "AI", ""),
    ("Anthropic", "AI", ""),
    ("NVIDIA", "AI/Hardware", "Omniverse"),
    ("Verizon Private Network", "Telco", ""),
]

existing_names = {c["name"].lower() for c in COMPANIES}

added = 0
with open("companies_db.py", "a", encoding="utf-8") as f:
    for name, cat, keywords in new_entries:
        if name.lower() not in existing_names:
            kwds = "[]"
            if keywords:
                klist = [k.strip() for k in keywords.split(",") if k.strip()]
                # Add basic engineering keywords as well
                klist.extend(["senior engineer", "software engineer"])
                kwds = repr(klist)
            else:
                kwds = "['senior engineer', 'backend']"
                
            entry = {
                "name": name,
                "category": cat,
                "career_url": "",
                "salary_range": "Market Standard",
                "brand": 4, "growth": 4, "wlb": 4,
                "interview_rounds": [],
                "key_topics": [],
                "prep_resources": [],
            }
            # Add manually to dict repr string to insert search_keywords
            dict_str = repr(entry)
            dict_str = dict_str[:-1] + f", 'search_keywords': {kwds}, 'active': False}}"
            f.write(f"\nCOMPANIES.append({dict_str})\n")
            added += 1

print(f"Added {added} companies successfully.")
