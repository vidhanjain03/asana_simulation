import random
from datetime import datetime, timedelta
from utils.constants import PROJECT_TEMPLATES

DEFAULT_SECTIONS = ["To Do", "In Progress", "Review", "Done"]

def get_random_date_within(start_date_str, days_forward=30):
    start = datetime.fromisoformat(start_date_str)
    delta = random.randint(1, days_forward * 24 * 60 * 60)
    return (start + timedelta(seconds=delta)).isoformat()

def get_team_members(cursor, team_id):
    cursor.execute("SELECT user_id FROM team_memberships WHERE team_id = ?", (team_id,))
    return [row[0] for row in cursor.fetchall()]

def create_sections_for_project(cursor, project_id, start_section_id):
    """Creates sections returning the list of IDs used."""
    section_ids = []
    current_id_num = start_section_id
    
    for index, name in enumerate(DEFAULT_SECTIONS):
        sec_id = f"SECT-{current_id_num:05d}"
        
        cursor.execute(
            "INSERT INTO sections (id, project_id, name, order_index) VALUES (?, ?, ?, ?)",
            (sec_id, project_id, name, index)
        )
        section_ids.append(sec_id)
        current_id_num += 1
        
    return section_ids, current_id_num

def run_project_generation(conn):
    print("\n--- PHASE 2: PROJECTS & SECTIONS ---")
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, name, created_at FROM teams")
    teams = cursor.fetchall()
    
    project_counter = 1
    section_counter = 1
    
    for team_id, team_name, team_created_at in teams:
        members = get_team_members(cursor, team_id)
        if not members: continue
            
        template_key = "Engineering"
        for key in PROJECT_TEMPLATES.keys():
            if key in team_name:
                template_key = key
                break
        
        num_projects = random.randint(3, 6)
        
        for _ in range(num_projects):
            p_id = f"PROJ-{project_counter:04d}"
            project_counter += 1
            
            p_name = random.choice(PROJECT_TEMPLATES[template_key])
            p_name = f"{p_name} - {random.choice(['Alpha', 'Beta', 'Q1', 'Q2'])}"
            
            owner_id = random.choice(members)
            status = random.choice(['On Track', 'At Risk', 'Off Track', 'On Hold', 'Completed'])
            created_at = get_random_date_within(team_created_at, days_forward=30)
            due_date = get_random_date_within(created_at, days_forward=90)
            
            cursor.execute(
                """INSERT INTO projects (id, team_id, owner_id, name, status, due_date, created_at) 
                VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (p_id, team_id, owner_id, p_name, status, due_date, created_at)
            )
            
            _, section_counter = create_sections_for_project(cursor, p_id, section_counter)
            
    conn.commit()
    print(f"  ... Created {project_counter-1} Projects")