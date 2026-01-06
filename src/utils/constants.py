# Source: Y Combinator & Crunchbase Top Companies
REAL_COMPANY_NAMES = [
    "Stripe", "Airbnb", "DoorDash", "Coinbase", "Dropbox", 
    "GitLab", "Reddit", "Twitch", "PagerDuty", "Brex"
]

# Source: Common corporate departments
TEAMS_LIST = [
    {"name": "Engineering", "description": "Core product development and infrastructure"},
    {"name": "Product", "description": "Product management and strategy"},
    {"name": "Design", "description": "UI/UX and brand design"},
    {"name": "Marketing", "description": "Growth, content, and product marketing"},
    {"name": "Sales", "description": "Enterprise and mid-market sales"},
    {"name": "Customer Success", "description": "Support and client onboarding"},
    {"name": "HR & People", "description": "Recruiting and employee experience"},
    {"name": "Finance", "description": "Accounting and payroll"},
    {"name": "Legal", "description": "Compliance and contracts"},
    {"name": "IT", "description": "Internal tools and security"}
]

# Source: US Census Data (Common first/last names)
FIRST_NAMES = [
    "James", "Mary", "Robert", "Patricia", "John", "Jennifer", 
    "Michael", "Linda", "David", "Elizabeth", "William", "Barbara",
    "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah",
    "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", 
    "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez",
    "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore"
]

# Source: Tech industry standard roles
ROLES = ["Admin", "Member", "Member", "Member", "Member", "Guest"] # Weighted for distribution

# Project Templates (Source: Asana Public Templates)
PROJECT_TEMPLATES = {
    "Engineering": [
        "Q1 Roadmap", "Bug Tracker", "Server Migration", "API Documentation", "Sprint 24"
    ],
    "Marketing": [
        "Q1 Brand Campaign", "Social Media Calendar", "Customer Case Studies", "Website Redesign"
    ],
    "HR & People": [
        "New Hire Onboarding", "Performance Reviews", "Office Move", "Holiday Party Planning"
    ]
}