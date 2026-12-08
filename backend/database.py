import sqlite3
# Defines the name and location of the SQLite database file.
# SQLite will create this file if it does not already exist.

DATABASE = "pjordan_os.db"


 #   Establishes a connection to the SQLite database.
 #   Returns:
 #       sqlite3.Connection: An active database connection
 #       configured to return query results as named rows.
 #   """

def get_db():
# Opens a connection to the database file.
    connection = sqlite3.connect(DATABASE)
#Configures query results to behave like dictionaries.
    connection.row_factory = sqlite3.Row
# This allows columns to be accessed by name instead of index.
    return connection
# Returns the active database connection to the caller.


  #Initializes the application database.

  #  Creates the tasks table if it does not already exist.
  #  This prevents the application from attempting to use
  # a table that hasn't been created.

def init_db():
 #  Establish a connection to the SQLite database.
    connection = get_db()
 # Execute an SQL statement to create the tasks table.
    # IF NOT EXISTS prevents an error if the table already exists.
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    # Saves the database changes.
    connection.commit()
    # Closes the database connection to release resources.
    connection.close()

# Checks whether this file is being executed directly.
# If imported into another Python file, this block will not run.
if __name__ == "__main__":
# Initialize the database and create the tasks table.
    init_db()
# Display confirmation in the terminal.
    print("Pjordan OS database initialized.")
