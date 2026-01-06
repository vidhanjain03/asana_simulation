PRAGMA foreign_keys = ON;

-- 1. ORGANIZATIONS
CREATE TABLE IF NOT EXISTS organizations (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    domain TEXT NOT NULL,
    created_at TEXT NOT NULL 
);

-- 2. TEAMS
CREATE TABLE IF NOT EXISTS teams (
    id TEXT PRIMARY KEY,
    organization_id TEXT NOT NULL,
    name TEXT NOT NULL,
    description TEXT,
    created_at TEXT NOT NULL,
    FOREIGN KEY (organization_id) REFERENCES organizations(id)
);

-- 3. USERS
-- The employees.
CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY, -- UUID
    organization_id TEXT NOT NULL,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    role TEXT CHECK(role IN ('Admin', 'Member', 'Guest')) DEFAULT 'Member',
    created_at TEXT NOT NULL,
    FOREIGN KEY (organization_id) REFERENCES organizations(id)
);

-- 4. TEAM_MEMBERSHIPS
CREATE TABLE IF NOT EXISTS team_memberships (
    user_id TEXT NOT NULL,
    team_id TEXT NOT NULL,
    is_team_admin INTEGER DEFAULT 0,
    joined_at TEXT NOT NULL,
    PRIMARY KEY (user_id, team_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (team_id) REFERENCES teams(id)
);

-- 5. PROJECTS
CREATE TABLE IF NOT EXISTS projects (
    id TEXT PRIMARY KEY, 
    team_id TEXT NOT NULL,
    owner_id TEXT, 
    name TEXT NOT NULL,
    description TEXT,
    status TEXT CHECK(status IN ('On Track', 'At Risk', 'Off Track', 'On Hold', 'Completed')),
    due_date TEXT,
    created_at TEXT NOT NULL,
    archived INTEGER DEFAULT 0,
    FOREIGN KEY (team_id) REFERENCES teams(id),
    FOREIGN KEY (owner_id) REFERENCES users(id)
);

-- 6. SECTIONS
CREATE TABLE IF NOT EXISTS sections (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL,
    name TEXT NOT NULL,
    order_index INTEGER NOT NULL,
    FOREIGN KEY (project_id) REFERENCES projects(id)
);

-- 7. TASKS
CREATE TABLE IF NOT EXISTS tasks (
    id TEXT PRIMARY KEY,
    project_id TEXT NOT NULL,
    section_id TEXT,
    assignee_id TEXT,
    parent_task_id TEXT,
    name TEXT NOT NULL,
    description TEXT,
    

    completed INTEGER DEFAULT 0,
    completed_at TEXT,
    due_date TEXT,
    created_at TEXT NOT NULL,
    
    FOREIGN KEY (project_id) REFERENCES projects(id),
    FOREIGN KEY (section_id) REFERENCES sections(id),
    FOREIGN KEY (assignee_id) REFERENCES users(id),
    FOREIGN KEY (parent_task_id) REFERENCES tasks(id) ON DELETE CASCADE
);

-- 8. COMMENTS
CREATE TABLE IF NOT EXISTS comments (
    id TEXT PRIMARY KEY,
    task_id TEXT NOT NULL,
    author_id TEXT NOT NULL,
    content TEXT NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (task_id) REFERENCES tasks(id) ON DELETE CASCADE,
    FOREIGN KEY (author_id) REFERENCES users(id)
);

-- 9. TAGS
CREATE TABLE IF NOT EXISTS tags (
    id TEXT PRIMARY KEY, 
    name TEXT NOT NULL UNIQUE,
    color TEXT 
);

-- 10. TASK_TAGS
CREATE TABLE IF NOT EXISTS task_tags (
    task_id TEXT NOT NULL,
    tag_id TEXT NOT NULL,
    PRIMARY KEY (task_id, tag_id),
    FOREIGN KEY (task_id) REFERENCES tasks(id) ON DELETE CASCADE,
    FOREIGN KEY (tag_id) REFERENCES tags(id) ON DELETE CASCADE
);

-- 11. CUSTOM_FIELD_DEFINITIONS
CREATE TABLE IF NOT EXISTS custom_field_definitions (
    id TEXT PRIMARY KEY, 
    project_id TEXT NOT NULL,
    name TEXT NOT NULL,
    field_type TEXT CHECK(field_type IN ('text', 'number', 'enum', 'date')),
    options TEXT,
    FOREIGN KEY (project_id) REFERENCES projects(id)
);

-- 12. CUSTOM_FIELD_VALUES
CREATE TABLE IF NOT EXISTS custom_field_values (
    task_id TEXT NOT NULL,
    field_definition_id TEXT NOT NULL,
    value TEXT,
    PRIMARY KEY (task_id, field_definition_id),
    FOREIGN KEY (task_id) REFERENCES tasks(id) ON DELETE CASCADE,
    FOREIGN KEY (field_definition_id) REFERENCES custom_field_definitions(id) ON DELETE CASCADE
);

CREATE INDEX idx_tasks_project ON tasks(project_id);
CREATE INDEX idx_tasks_assignee ON tasks(assignee_id);
CREATE INDEX idx_tasks_parent ON tasks(parent_task_id);
CREATE INDEX idx_comments_task ON comments(task_id);