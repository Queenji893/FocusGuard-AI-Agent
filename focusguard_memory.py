import sqlite3
import datetime

def initialize_database():
    """
    Day 3 concept: Initializes a local SQLite database to store 
    user history and state parameters across sessions.
    """
    connection = sqlite3.connect("focus_guard_memory.db")
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS distraction_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            log_date TEXT,
            application_name TEXT,
            minutes_spent INTEGER,
            computed_rank_loss INTEGER
        )
    """)
    connection.commit()
    connection.close()

def save_session_state(app_name, minutes, rank_loss):
    """
    Saves the active session attributes and returns the daily cumulative sum 
    to ensure long-term context memory for the mentor agent.
    """
    connection = sqlite3.connect("focus_guard_memory.db")
    cursor = connection.cursor()
    today_date = datetime.date.today().strftime("%Y-%m-%d")
    
    # Inserting the new tracking entry into database
    cursor.execute("""
        INSERT INTO distraction_logs (log_date, application_name, minutes_spent, computed_rank_loss) 
        VALUES (?, ?, ?, ?)
    """, (today_date, app_name, minutes, rank_loss))
    connection.commit()
    
    # Querying the database to get the grand total of time wasted today
    cursor.execute("""
        SELECT SUM(minutes_spent) FROM distraction_logs WHERE log_date = ?
    """, (today_date,))
    grand_total_time = cursor.fetchone()[0]
    
    connection.close()
    return grand_total_time

if __name__ == "__main__":
    initialize_database()
    print("Database Architecture Configured Successfully: focus_guard_memory.db created.")
