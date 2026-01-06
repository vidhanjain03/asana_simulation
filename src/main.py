import sqlite3
import os
import sys

# Ensure we can find the modules in 'src'
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# Import our generator modules
from src.generators.users import run_user_generation
from src.generators.projects import run_project_generation
from src.generators.tasks import run_task_generation
from src.generators.metadata import run_metadata_generation

# --- CONFIGURATION ---
# Save the database inside the 'output' folder
OUTPUT_DIR = "output"
DB_NAME = os.path.join(OUTPUT_DIR, "asana_simulation.sqlite")
SCHEMA_FILE = "schema.sql"

def init_db():
    """Deletes old DB and creates a new one from schema.sql"""
    
    # 1. Create the output directory if it doesn't exist
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 2. Delete old database file if it exists
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
        print(f"Deleted old database: {DB_NAME}")

    # 3. Create new connection
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # 4. Load schema
    try:
        with open(SCHEMA_FILE, 'r') as f:
            schema_sql = f.read()
            cursor.executescript(schema_sql)
        print(f"Created new database with schema from {SCHEMA_FILE}")
    except FileNotFoundError:
        print(f"Error: Could not find '{SCHEMA_FILE}'. Make sure it is in the root folder.")
        sys.exit(1)
        
    return conn

def main():
    print("Starting Asana Simulation Generator...")
    print(f"Output path: {os.path.abspath(DB_NAME)}\n")
    
    # 1. Setup Database
    conn = init_db()
    
    # 2. Run Generators in sequence
    try:
        # 2. Run Generators
        run_user_generation(conn)

        run_project_generation(conn)

        run_task_generation(conn)

        run_metadata_generation(conn)
    
    except Exception as e:
        print(f"\n An error occurred during generation: {e}")
        conn.close()
        sys.exit(1)
    
    conn.close()
    print("\n Simulation Complete! Database is ready in the 'output' folder.")

if __name__ == "__main__":
    main()