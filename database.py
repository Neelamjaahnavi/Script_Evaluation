import sqlite3

DB_NAME = "evaluator.db"

def init_db():
    """Initializes the database tables if they do not exist."""
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    c = conn.cursor()
    
    # Table for Questions set by Teachers
    c.execute('''
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            ref_answer TEXT NOT NULL,
            max_score INT NOT NULL
        )
    ''')
    
    # Table for Student Submissions & Evaluations
    c.execute('''
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            q_id INT NOT NULL,
            student_answer TEXT NOT NULL,
            score FLOAT NOT NULL,
            similarity FLOAT NOT NULL,
            feedback TEXT NOT NULL,
            teacher_review TEXT DEFAULT 'Pending Review',
            FOREIGN KEY (q_id) REFERENCES questions (id)
        )
    ''')
    
    conn.commit()
    conn.close()

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)
