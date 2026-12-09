"""Load Dhwani Jain's resume into the Career Platform database.

Source: "Dhwani Jain Resume (Updated).pdf"

Re-runnable: wipes the existing profile and its dependent rows, then reloads.
Dates are month-precision from the resume and stored as the first of the month.

Usage:  python -m scripts.seed_resume
"""
from __future__ import annotations

from app.db import connect, init_schema

PROFILE = {
    "full_name": "Dhwani Jain",
    # Derived from the education + current-role lines; the resume has no
    # headline or summary section of its own.
    "headline": "Information Systems & Business Analytics student at Loyola Marymount University",
    "summary": None,
    "location": "Los Angeles, CA",
    "pronouns": None,
    "preferred_role": None,
    "availability_status": None,
}

CONTACTS = [
    ("email", "Email", "dhwanijain2905@gmail.com", "mailto:dhwanijain2905@gmail.com", 1),
    ("phone", "Phone", "+1 (323) 532-5205", "tel:+13235325205", 0),
    ("linkedin", "LinkedIn", "linkedin.com/in/dhwani-jain2", "https://www.linkedin.com/in/dhwani-jain2", 0),
    ("github", "GitHub", "github.com/djain2905", "https://github.com/djain2905", 0),
]

EDUCATION = [
    {
        "institution": "Loyola Marymount University (LMU)",
        "degree": "Bachelor of Science",
        "field_of_study": "Information Systems and Business Analytics, minor in Computer Science",
        "location": "Los Angeles, CA",
        "start_date": None,
        "end_date": "2027-05-01",
        "is_expected": 1,
        "description": (
            "Coursework: Network & Cloud Computing, Systems Analysis & Design, "
            "Computer Systems Organization, Data Structures & Applications, "
            "Database Management Systems, Business Applications using SQL, "
            "Computer Programming, Computer Graphics"
        ),
    },
    {
        "institution": "Universal American School, Dubai",
        "degree": "International Baccalaureate Diploma",
        "field_of_study": None,
        "location": "Dubai, U.A.E.",
        "start_date": None,
        "end_date": "2023-05-01",
        "is_expected": 0,
        "description": None,
    },
]

EXPERIENCE = [
    {
        "company_name": "Operations and Supply Chain Management",
        "role_title": "Student Research Assistant",
        "employment_type": "Part-time",
        "location": "Los Angeles, CA",
        "start_date": "2026-10-01",
        "end_date": None,
        "is_current": 1,
        "highlights": [
            "Support a systematic review of 635+ papers mapping emerging tech across 11 supply chain processes to identify research gaps.",
            "Developed a Python pipeline that pulls bibliographic data from the Crossref REST API with cursor pagination, retry/backoff logic, and on-disk caching, retrieving 12,340 records across 50 academic journals.",
            "Integrated Semantic Scholar, OpenAlex, Springer, and Elsevier APIs, cutting missing abstracts from 83% to 10%.",
        ],
    },
    {
        "company_name": "Independent",
        "role_title": "AI Solutions Engineer",
        "employment_type": "Self-employed",
        "location": "Los Angeles, CA / New York, NY",
        "start_date": "2026-06-01",
        "end_date": None,
        "is_current": 1,
        "highlights": [
            "Build production AI tools and agentic workflows for consumer brands using Python, LLM APIs, and cloud platforms; partnering directly with founders to take prototypes into production.",
            "Doré Skincare: Built an inventory operating system integrating Shopify, Amazon, and Notion APIs into one database; automated daily syncs and month-end closes, replacing manual pulls from three platforms.",
            "Apostle: Built an outreach pipeline in Python using the Claude API and Firecrawl web scraping. Engineered a 100-point weighted scoring model with engagement-based filtering and deduplication to generate multi-channel outreach.",
            "HUM Nutrition: Automated weekly Ulta Beauty sales reporting that loads retail data into PostgreSQL on a GitHub Actions schedule, cutting manual reporting time by 75%.",
        ],
    },
    {
        "company_name": "DecisionNext",
        "role_title": "Data Analytics Engineer Intern",
        "employment_type": "Internship",
        "location": "San Francisco, CA",
        "start_date": "2026-06-01",
        "end_date": "2026-08-01",
        "is_current": 0,
        "highlights": [
            "Built 24+ automated ETL pipelines in Python ingesting trade, water, and satellite data from 15+ sources across REST APIs, web scraping, and PDF parsing – standardizing all outputs into a self-archiving schema.",
            "Led a regression analysis to identify the drivers of Australian rice supply, testing 6 variables across 8 months against two targets using correlation analysis, multi-model OLS regression, and year-over-year detrending.",
            "Presented findings to stakeholders, proposing a forecasting approach to close the benchmark model's 50%+ error.",
        ],
    },
    {
        "company_name": "Scorpio Tankers",
        "role_title": "Business Analyst Intern",
        "employment_type": "Internship",
        "location": "Greenwich, CT",
        "start_date": "2025-06-01",
        "end_date": "2025-08-01",
        "is_current": 0,
        "highlights": [
            "Evaluated a capital investment in an LNG bunkering vessel supporting the shift to lower-carbon fuels; built scenario-based financial models and presented to 30+ stakeholders, including senior leadership.",
            "Built a Prophet time-series model to forecast vessel incidents and turned the outputs into a high-visibility risk report that flagged operational and safety exposures for the operations team.",
            "Completed on-site fieldwork aboard the product tanker STI Modest, working with crew to see vessel operations.",
        ],
    },
    {
        "company_name": "GeoServe Energy Transport DMCC",
        "role_title": "Product Development Intern",
        "employment_type": "Internship",
        "location": "Dubai, U.A.E.",
        "start_date": "2024-06-01",
        "end_date": "2024-07-01",
        "is_current": 0,
        "highlights": [
            "Ran KPI analysis on marine fuel sales and validated UAT data in Power BI operations dashboards.",
            "Completed DeepLearning.AI database-agent and AI data-retrieval modules; applied them to speed up operational data analysis.",
        ],
    },
]

# The resume's "Awards and Projects" section: the MLflow agent is a project;
# the two competition entries carry project detail, so they appear both here
# and under ACHIEVEMENTS.
PROJECTS = [
    {
        "title": "MLflow Triage Agent",
        "slug": "mlflow-triage-agent",
        "short_description": "AI agent on AWS that sorts MLflow's GitHub issues for a product manager and answers questions about which bugs and feature requests are coming in, in which product areas, and why.",
        "repo_url": None,
        "external_url": "/blog/mlflow-triage",
        "featured": 1,
        "start_date": None,
        "end_date": None,
        "highlights": [
            "Built a scheduled pipeline on AWS (EC2, RDS, PostgreSQL) that pulls new MLflow GitHub issues every 15 minutes and labels each by type, product area, and reason with the Claude API.",
            "Built an AI agent with a read-only database tool, step limit, and refusal rules; evaluated with code-checked Promptfoo tests.",
        ],
    },
    {
        "title": "LMU Datathon - 1st Place Winner",
        "slug": "lmu-datathon",
        "short_description": "First place out of 150+ participants from 18+ universities, analyzing the impact of meal break regulations on EMT operations.",
        "repo_url": None,
        "external_url": None,
        "featured": 1,
        "start_date": None,
        "end_date": None,
        "highlights": [
            "Competed against 150+ participants from 18+ universities; analyzed how meal break regulations affect EMT operations using Python, SQL, and Excel; presented to 10+ industry judges.",
        ],
    },
    {
        "title": "Auto Recall Risk & Stock Impact Analysis",
        "slug": "auto-recall-risk-stock-impact",
        "short_description": "Finalist at Manhattan University's Business Analytics Competition 2026; NLP severity classifier and event-study model linking vehicle recalls to abnormal stock returns.",
        "repo_url": None,
        "external_url": None,
        "featured": 1,
        "start_date": None,
        "end_date": "2026-01-01",
        "highlights": [
            "Competed against 100+ participants from 21+ universities; analyzed 18,000+ NHTSA vehicle recall records; built an NLP severity classifier and event-study model linking recall intensity to abnormal stock returns across 15+ global OEMs.",
            "Presented real-time investment signals and a backtested buy/avoid framework under live new data conditions.",
        ],
    },
]

# (name, category, proficiency_level). The page shows names only, so a
# language's level is part of its display name.
_TECHNICAL = ["Python", "SQL", "R", "C++", "Java", "JavaScript", "PostgreSQL",
              "Snowflake", "dbt", "pandas", "Claude API", "Agentic workflows",
              "NLP", "REST APIs", "ETL"]
_TOOLS = ["AWS", "Azure", "Docker", "Vercel", "Railway", "Next.js", "Streamlit",
          "Firecrawl", "Tableau", "Power BI", "Microsoft Excel", "Databricks"]
SKILLS = (
    [(n, "Technical", None) for n in _TECHNICAL]
    + [(n, "Tools", None) for n in _TOOLS]
    + [
        ("English (native)", "Language", "Native"),
        ("Hindi (native)", "Language", "Native"),
        ("Spanish (conversational)", "Language", "Conversational"),
        ("Arabic (conversational)", "Language", "Conversational"),
    ]
)

CERTIFICATIONS: list[dict] = []

ACHIEVEMENTS = [
    {
        "title": "1st Place - LMU Datathon",
        "description": "First place against 150+ participants from 18+ universities.",
        "date_earned": None,
        "source": "LMU Datathon",
    },
    {
        "title": "Finalist - Manhattan University Business Analytics Competition 2026",
        "description": "Finalist against 100+ participants from 21+ universities nationwide.",
        "date_earned": "2026-01-01",
        "source": "Manhattan University",
    },
]


def seed(conn) -> dict[str, int]:
    cur = conn.cursor()

    # Idempotent reload: drop this person and let cascades clear dependents.
    cur.execute("DELETE FROM person_profile WHERE full_name = %s", (PROFILE["full_name"],))
    cur.execute("DELETE FROM skill")

    pid = cur.execute(
        """INSERT INTO person_profile
           (full_name, headline, summary, location, pronouns,
            preferred_role, availability_status)
           VALUES (%(full_name)s, %(headline)s, %(summary)s, %(location)s, %(pronouns)s,
                   %(preferred_role)s, %(availability_status)s)
           RETURNING id""",
        PROFILE,
    ).fetchone()["id"]

    for i, (ctype, label, value, url, primary) in enumerate(CONTACTS):
        cur.execute(
            """INSERT INTO contact_method
               (profile_id, type, label, value, url, is_primary, order_index)
               VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            (pid, ctype, label, value, url, bool(primary), i),
        )

    for i, ed in enumerate(EDUCATION):
        cur.execute(
            """INSERT INTO education_record
               (profile_id, institution, degree, field_of_study, location,
                start_date, end_date, is_expected, description, order_index)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
            (pid, ed["institution"], ed["degree"], ed["field_of_study"],
             ed["location"], ed["start_date"], ed["end_date"],
             bool(ed["is_expected"]), ed["description"], i),
        )

    for i, job in enumerate(EXPERIENCE):
        eid = cur.execute(
            """INSERT INTO role_experience
               (profile_id, company_name, role_title, employment_type, location,
                start_date, end_date, is_current, order_index)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
               RETURNING id""",
            (pid, job["company_name"], job["role_title"], job["employment_type"],
             job["location"], job["start_date"], job["end_date"],
             bool(job["is_current"]), i),
        ).fetchone()["id"]
        for j, body in enumerate(job["highlights"]):
            cur.execute(
                "INSERT INTO experience_highlight (experience_id, body, order_index) VALUES (%s, %s, %s)",
                (eid, body, j),
            )

    for i, proj in enumerate(PROJECTS):
        prid = cur.execute(
            """INSERT INTO project
               (profile_id, title, slug, short_description, start_date, end_date,
                external_url, repo_url, featured, order_index)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
               RETURNING id""",
            (pid, proj["title"], proj["slug"], proj["short_description"],
             proj["start_date"], proj["end_date"], proj["external_url"],
             proj["repo_url"], bool(proj["featured"]), i),
        ).fetchone()["id"]
        for j, body in enumerate(proj["highlights"]):
            cur.execute(
                "INSERT INTO project_highlight (project_id, body, order_index) VALUES (%s, %s, %s)",
                (prid, body, j),
            )

    for i, (name, category, level) in enumerate(SKILLS):
        sid = cur.execute(
            "INSERT INTO skill (name, category, sort_order) VALUES (%s, %s, %s) RETURNING id",
            (name, category, i),
        ).fetchone()["id"]
        cur.execute(
            """INSERT INTO skill_proficiency (profile_id, skill_id, proficiency_level)
               VALUES (%s, %s, %s)""",
            (pid, sid, level),
        )

    for cert in CERTIFICATIONS:
        cur.execute(
            """INSERT INTO certification (profile_id, name, issuer, date_earned, credential_url)
               VALUES (%s, %s, %s, %s, %s)""",
            (pid, cert["name"], cert["issuer"], cert["date_earned"], cert["credential_url"]),
        )

    for i, ach in enumerate(ACHIEVEMENTS):
        cur.execute(
            """INSERT INTO achievement
               (profile_id, title, description, date_earned, source, order_index)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (pid, ach["title"], ach["description"], ach["date_earned"], ach["source"], i),
        )

    conn.commit()

    counts = {}
    for table in ("person_profile", "contact_method", "education_record",
                  "role_experience", "experience_highlight", "project",
                  "project_highlight", "skill", "skill_proficiency",
                  "certification", "achievement"):
        counts[table] = conn.execute(f"SELECT COUNT(*) AS n FROM {table}").fetchone()["n"]
    return counts


def main() -> None:
    with connect() as conn:
        init_schema(conn)
        counts = seed(conn)
        where = f"{conn.info.host}/{conn.info.dbname}"
    print(f"Seeded {where}")
    for table, n in counts.items():
        print(f"  {table:<22} {n}")


if __name__ == "__main__":
    main()
