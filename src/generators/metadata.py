import random

TAG_LIST = ["Urgent", "Bug", "Feature", "Documentation", "Blocked", "Needs Review", "Q1 Goal"]

CUSTOM_FIELD_TEMPLATES = {
    "Engineering": [
        {"name": "Priority", "type": "enum", "options": ["High", "Medium", "Low"]},
        {"name": "Story Points", "type": "number", "options": None},
        {"name": "Environment", "type": "enum", "options": ["Prod", "Staging", "Dev"]}
    ],
    "Marketing": [
        {"name": "Channel", "type": "enum", "options": ["Social", "Email", "Blog", "Ads"]},
        {"name": "Budget", "type": "number", "options": None},
        {"name": "Approver", "type": "text", "options": None}
    ],
    "General": [
        {"name": "Confidence", "type": "enum", "options": ["High", "Low"]},
    ]
}

def run_metadata_generation(conn):
    print("\n--- PHASE 4: METADATA (TAGS & CUSTOM FIELDS) ---")
    cursor = conn.cursor()

 
    # PART 1: TAGS & TASK_TAGS
    print("  ... Creating Tags")
    tag_ids = []
    
    for i, tag_name in enumerate(TAG_LIST, 1):
        t_id = f"TAG-{i:03d}"
        color = random.choice(["#FF0000", "#00FF00", "#0000FF", "#FFFF00", "#CCCCCC"])
        
        cursor.execute("INSERT OR IGNORE INTO tags (id, name, color) VALUES (?, ?, ?)", 
                       (t_id, tag_name, color))
        tag_ids.append(t_id)


    print("  ... Tagging Tasks")
    cursor.execute("SELECT id FROM tasks WHERE parent_task_id IS NULL")
    task_ids = [row[0] for row in cursor.fetchall()]

    for task_id in task_ids:
        if random.random() < 0.30:
            chosen_tags = random.sample(tag_ids, k=random.randint(1, 2))
            for tag_id in chosen_tags:
                cursor.execute("INSERT OR IGNORE INTO task_tags (task_id, tag_id) VALUES (?, ?)", 
                               (task_id, tag_id))

    # PART 2: CUSTOM FIELDS
    print("  ... Creating Custom Fields")
    
    cursor.execute("SELECT id, name FROM projects")
    projects = cursor.fetchall()
    
    cf_def_counter = 1
    
    for project_id, project_name in projects:
        p_type = "General"
        if "Bug" in project_name or "API" in project_name or "Server" in project_name or "Sprint" in project_name:
            p_type = "Engineering"
        elif "Brand" in project_name or "Social" in project_name or "Website" in project_name:
            p_type = "Marketing"

        project_field_defs = [] 
        
        for template in CUSTOM_FIELD_TEMPLATES[p_type]:
            cf_id = f"CFDEF-{cf_def_counter:04d}" 
            cf_def_counter += 1
            
            options_str = str(template["options"]) if template["options"] else None
            cursor.execute("""
                INSERT INTO custom_field_definitions (id, project_id, name, field_type, options)
                VALUES (?, ?, ?, ?, ?)
            """, (cf_id, project_id, template["name"], template["type"], options_str))
            
            project_field_defs.append(template | {"id": cf_id})

        cursor.execute("SELECT id FROM tasks WHERE project_id = ?", (project_id,))
        project_tasks = [row[0] for row in cursor.fetchall()]
        
        for task_id in project_tasks:
            for field in project_field_defs:
                if random.random() < 0.6:
                    val = ""
                    if field["type"] == "enum":
                        val = random.choice(field["options"])
                    elif field["type"] == "number":
                        val = str(random.randint(1, 100))
                    elif field["type"] == "text":
                        val = "Approved by Manager"
                    
                    cursor.execute("""
                        INSERT INTO custom_field_values (task_id, field_definition_id, value)
                        VALUES (?, ?, ?)
                    """, (task_id, field["id"], val))

    conn.commit()
    print("  ... Metadata Generation Complete.")