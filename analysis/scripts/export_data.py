import sqlite3
import os
import sys
import re

def clean_text(text):
    if not text:
        return ""
    # Remove newlines to keep record on one line for Pig
    text = text.replace('\n', ' ').replace('\r', ' ')
    # Remove special characters that might break CSV/Pig loading if not using a complex loader
    # Keeping it simple for PigStorage()
    text = re.sub(r'[^\w\s.,?!]', '', text)
    return text.strip()

def export_data(db_path):
    if not os.path.exists(db_path):
        print(f"Error: Database not found at {db_path}")
        sys.exit(1)

    print(f"Exporting data from {db_path}...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Query to get both answers
    cursor.execute("SELECT original_best_answer, llm_generated_answer FROM query_results")
    rows = cursor.fetchall()
    conn.close()

    print(f"Found {len(rows)} records.")

    human_file = "/app/data/human_answers.txt"
    llm_file = "/app/data/llm_answers.txt"

    with open(human_file, 'w', encoding='utf-8') as fh, \
         open(llm_file, 'w', encoding='utf-8') as fl:
        
        for human, llm in rows:
            fh.write(clean_text(human) + "\n")
            fl.write(clean_text(llm) + "\n")

    print(f"Exported to {human_file} and {llm_file}")

if __name__ == "__main__":
    # Default to the first DB found if not specified, or specific one passed as env
    db_path = os.environ.get('SQLITE_DB_PATH', '/app/data/results_exp1.db')
    
    # Check if specific file exists, otherwise look for any results DB
    if not os.path.exists(db_path):
        print(f"Warning: {db_path} not found. Searching for other databases...")
        files = [f for f in os.listdir('/app/data') if f.startswith('results_') and f.endswith('.db')]
        if files:
            db_path = os.path.join('/app/data', files[0])
            print(f"Using found database: {db_path}")
        else:
            print("No database found in /app/data.")
            sys.exit(1)
            
    export_data(db_path)
