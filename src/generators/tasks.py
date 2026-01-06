import random
from datetime import datetime, timedelta

TASK_VERBS = ["Fix", "Update", "Create", "Review", "Deploy", "Investigate", "Design"]
TASK_NOUNS = ["Button", "API", "Database", "Header", "Login Page", "Report", "Icon", "Server"]

def get_random_date_after(start_date_str, days_forward=14):
    start = datetime.fromisoformat(start_date_str)
    delta = random.randint(1, days_forward * 24 * 60 * 60)
    return (start + timedelta(seconds=delta)).isoformat()

def generate_task_content():
    return f"{random.choice(TASK_VERBS)} the {random.choice(TASK_NOUNS)} issue"

def run_task_generation(conn):
    print("\n--- PHASE 3: TASKS, SUBTASKS & COMMENTS ---")
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, team_id, created_at FROM projects")
    projects = cursor.fetchall()
    
    task_counter = 1
    comment_counter = 1
    
    for project_id, team_id, project_created_at in projects:
        cursor.execute("SELECT id FROM sections WHERE project_id = ?", (project_id,))
        sections = [row[0] for row in cursor.fetchall()]
        
        cursor.execute("SELECT user_id FROM team_memberships WHERE team_id = ?", (team_id,))
        potential_assignees = [row[0] for row in cursor.fetchall()]
        
        if not sections or not potential_assignees: continue

        for _ in range(random.randint(10, 20)):
            task_id = f"TASK-{task_counter:05d}"
            task_counter += 1
            
            name = generate_task_content()
            section_id = random.choice(sections)
            assignee_id = random.choice(potential_assignees) if random.random() > 0.2 else None
            
            created_at = get_random_date_after(project_created_at)
            due_date = get_random_date_after(created_at, days_forward=10)
            
            completed = 0
            completed_at = None
            if random.random() > 0.6: 
                completed = 1
                completed_at = get_random_date_after(created_at, days_forward=5)
            
            cursor.execute("""
                INSERT INTO tasks (id, project_id, section_id, assignee_id, name, 
                                   created_at, due_date, completed, completed_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (task_id, project_id, section_id, assignee_id, name, created_at, due_date, completed, completed_at))
            
            if random.random() < 0.3:
                sub_id = f"TASK-{task_counter:05d}"
                task_counter += 1
                
                cursor.execute("""
                    INSERT INTO tasks (id, project_id, parent_task_id, name, created_at)
                    VALUES (?, ?, ?, ?, ?)
                """, (sub_id, project_id, task_id, f"Subtask: {name}", created_at))

            if random.random() < 0.4 and assignee_id:
                comment_id = f"COMM-{comment_counter:05d}"
                comment_counter += 1
                
                cursor.execute("""
                    INSERT INTO comments (id, task_id, author_id, content, created_at)
                    VALUES (?, ?, ?, ?, ?)
                """, (comment_id, task_id, assignee_id, "Working on this now.", created_at))

    conn.commit()
    print(f"  ... Created {task_counter-1} Tasks")