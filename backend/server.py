#IMPORTS AND DEPENDENCIES#
# Flask: Creates the web application and handles HTTP requests.
# jsonify: Converts Python dictionaries/lists into JSON responses.
# send_from_directory: Serves frontend files from a directory.
# request: Provides access to incoming HTTP request data.
from flask import Flask, jsonify, send_from_directory, request
# os: Handles file paths and environment variables.
import os

# sqlite3: Provides access to the local SQLite database.
import sqlite3

# urllib.request: Sends HTTP requests to external services.
import urllib.request

# urllib.error: Handles HTTP and connection-related errors.
import urllib.error

#APPLICATION CONFIGURATION#
# Creates the Flask application instance.
# This object manages application configuration and URL routes.
app = Flask(__name__)

# Defines the URL of the DefLab monitoring API.
# Flask uses this endpoint to retrieve remote server statistics.
DEFLAB_URL = "http://xxxxxxxxxxxxx:8080/api/stats"

# Retrieves the API key from the system environment.
# Keeps sensitive credentials outside the source code.
API_KEY = os.getenv("DEFLAB_API_KEY")


# Builds an absolute path to the SQLite database file.
# __file__ represents the location of this Python script.
# dirname() gets the directory containing this script.
# join() combines the directory with the database filename.
DATABASE = os.path.join(
    os.path.dirname(__file__),
    "pjordan_os.db"
)

#DATABASE CONNECTION#
    #Establishes a connection to the application's SQLite database.
    # Returns a connection configured to access query results
    #using column names.
    

def get_db():
    # Opens a connection to the SQLite database.
    conn = sqlite3.connect(DATABASE)
    
    # Allows database records to be accessed by column name.
    # Example: task["title"] instead of task[1].
    conn.row_factory = sqlite3.Row
    # Returns the active database connection.
    return conn

#FRONTEND FILE CONFIGURATION#
#Calculates the absolute path to the frontend directory.
# os.path.dirname(__file__) identifies the backend directory.
# ".." moves one directory level up to the project root.
# os.path.abspath() converts the result into an absolute path.
FRONTEND_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

#FRONTEND ROUTES#
#Handles requests to the root URL.
#Serves the dashboard's main HTML file. 
#Handles requests to the root URL.
#Serves the dashboard's main HTML file.

@app.route("/")
def home():
    # Sends index.html from the frontend directory to the client.
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/<path:filename>")
def frontend(filename):
    # Serves the requested file from the frontend directory.
    #Handles requests for additional frontend files.
    #Allows the browser to retrieve supporting files such as
    #CSS, JavaScript, images, and other static assets.
    
    return send_from_directory(FRONTEND_DIR, filename)

#DEFLAB SERVER MONITORING API#
#Retrieves system statistics from the remote DefLab server.
#Acts as an intermediary between the dashboard frontend and the DefLab monitoring API.

@app.route("/api/stats")
def stats():
    # Check whether the API key was successfully loaded.
    # If missing, return an error instead of sending an
    # unauthenticated request to DefLab.
    if not API_KEY:
        return jsonify({"error": "API key not configured"}), 500
    
    # Construct an HTTP request to the DefLab monitoring API.
    request = urllib.request.Request(
        DEFLAB_URL,
        
        # Attach the API key using Bearer authentication.
        # DefLab uses this header to authenticate the request.
        headers={
            "Authorization": f"Bearer {API_KEY}"
        }
    )

    try:
        # Send the HTTP request to DefLab.
        # timeout=5 prevents the application from waiting
        # indefinitely if the remote server does not respond.
        with urllib.request.urlopen(request, timeout=5) as response:
            
            # Read the response body and decode its bytes
            # into a UTF-8 string.
            data = response.read().decode("utf-8")

        return data, 200, {
            "Content-Type": "application/json"
        }
    except urllib.error.HTTPError as error:
        
        # Handle HTTP errors returned by the remote server.
        # Examples include 401 Unauthorized or 500 Server Error.
        return jsonify({
            "error": f"DefLab returned HTTP {error.code}"
        }), error.code
    except urllib.error.URLError as error:

        # Log connection errors for backend troubleshooting.
        print("DefLab connection error:", error)
        
        # Return HTTP 502 Bad Gateway because this backend
        # could not successfully communicate with DefLab.
        return jsonify({
            "error": "Could not connect to DefLab",
            "details": str(error)
        }), 502

# TASK MANAGEMENT API — READ#

@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    #Retrieves all tasks from the SQLite database.
    #Returns tasks in descending ID order (newest first).

    # Establish a connection to the database.
    conn = get_db()

    # Execute an SQL SELECT query.
    # fetchall() retrieves every matching database record.
    tasks = conn.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()

    # Close the database connection after retrieving the data.
    conn.close()

    # Convert SQLite Row objects into standard Python dictionaries.
    # jsonify() then serializes the list into a JSON response.
    return jsonify([dict(task) for task in tasks])

# TASK MANAGEMENT API — CREATE#

@app.route("/api/tasks", methods=["POST"])
def create_task():
    #Creates a new task in the SQLite database.
    #Receives a task title through an incoming JSON request.
    
    # Extract JSON data sent by the frontend.
    data = request.get_json()

    # Validate that JSON data exists and contains a task title.
    # Return HTTP 400 if the required information is missing.
    if not data or not data.get("title"):
        return jsonify({
            "error": "Task title is required"
        }), 400

    # Remove leading and trailing whitespace from the task title.
    title = data["title"].strip()

    # Establish a database connection.
    conn = get_db()

    # Insert a new task into the tasks table.
    # The ? placeholder uses parameterized SQL to help prevent
    # SQL injection from user-provided input.
    cursor = conn.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (title,)
    )

     # Commit the transaction to save the new task.
    conn.commit()

    # Retrieve the ID automatically assigned to the new record.
    task_id = cursor.lastrowid

    # Close the database connection.
    conn.close()

    # Return the newly created task as JSON.
    # HTTP 201 indicates that a resource was created successfully.
    return jsonify({
        "id": task_id,
        "title": title,
        "completed": 0
    }), 201

#TASK MANAGEMENT API — DELETE#

@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
     # Deletes a task using its unique database ID.
    #The task ID is captured directly from the URL.

    # Establish a database connection.
    conn = get_db()

    # Delete the task matching the provided ID.
    # Parameterized SQL protects the query from SQL injection.
    cursor = conn.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    # Commit the deletion to the database.
    conn.commit()

    # Determine how many database records were deleted.
    deleted = cursor.rowcount

    # Close the database connection.
    conn.close()

    # If no records were deleted, the requested task did not exist.
    if deleted == 0:
        return jsonify({
            "error": "Task not found"
        }), 404
   
    # Confirm that the task was successfully deleted.
    return jsonify({
        "message": "Task deleted"
    })

# 10. APPLICATION ENTRY POINT#
# Prevents the Flask development server from starting
# automatically when this file is imported by another module.
if __name__ == "__main__":
        
    # Start the Flask development server.
    app.run(
        host="127.0.0.1", # Listen only on the local machine.
        port=5000,        # Application listens on port 5000.
        debug=True        # Enable development debugging.
    )
