import random
from datetime import datetime, timedelta
from utils.constants import REAL_COMPANY_NAMES, TEAMS_LIST, FIRST_NAMES, LAST_NAMES, ROLES

def get_random_date(days_back=365):
    delta = random.randint(0, days_back * 24 * 60 * 60)
    date = datetime.now() - timedelta(seconds=delta)
    return date.isoformat()

def generate_organization(cursor):
    print("  ... Building Organization")
    company_name = random.choice(REAL_COMPANY_NAMES)
    
    org_id = "ORG-001" 
    
    domain = f"@{company_name.lower()}.com"
    cursor.execute(
        "INSERT INTO organizations (id, name, domain, created_at) VALUES (?, ?, ?, ?)",
        (org_id, company_name, domain, get_random_date(700))
    )
    return org_id, domain

def generate_teams(cursor, org_id):
    print("  ... Building Teams")
    team_ids = []
    
    for i, team_info in enumerate(TEAMS_LIST, 1):
        t_id = f"TEAM-{i:02d}"
        
        created_at = get_random_date(days_back=600)
        cursor.execute(
            "INSERT INTO teams (id, organization_id, name, description, created_at) VALUES (?, ?, ?, ?, ?)",
            (t_id, org_id, team_info["name"], team_info["description"], created_at)
        )
        team_ids.append(t_id)
    return team_ids

def generate_users_and_memberships(cursor, org_id, domain, team_ids, num_users=500):
    print(f"  ... Hiring {num_users} Employees")
    user_ids = []
    generated_emails = set()
    
    for i in range(1, num_users + 1):
        u_id = f"USER-{i:04d}"
        
        fname = random.choice(FIRST_NAMES)
        lname = random.choice(LAST_NAMES)
        
        while True:
            email = f"{fname.lower()}.{lname.lower()}{random.randint(1,999)}@{domain}"
            if email not in generated_emails:
                generated_emails.add(email)
                break
                
        role = random.choice(ROLES)
        joined_at = get_random_date(300)
        
        cursor.execute(
            "INSERT INTO users (id, organization_id, name, email, role, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (u_id, org_id, f"{fname} {lname}", email, role, joined_at)
        )
        
        primary_team = random.choice(team_ids)
        cursor.execute(
            "INSERT INTO team_memberships (user_id, team_id, joined_at) VALUES (?, ?, ?)",
            (u_id, primary_team, joined_at)
        )
        
        if random.random() < 0.10:
            second_team = random.choice(team_ids)
            if second_team != primary_team:
                cursor.execute(
                    "INSERT INTO team_memberships (user_id, team_id, joined_at) VALUES (?, ?, ?)",
                    (u_id, second_team, joined_at)
                )
        user_ids.append(u_id)
    return user_ids

def run_user_generation(conn):
    print("\n--- PHASE 1: USERS ---")
    cursor = conn.cursor()
    org_id, domain = generate_organization(cursor)
    team_ids = generate_teams(cursor, org_id)
    generate_users_and_memberships(cursor, org_id, domain, team_ids, num_users=5000)
    conn.commit()