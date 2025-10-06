from flask import Flask, jsonify
import pymysql

app = Flask(__name__)

# ✅ MySQL connection settings — use correct key names for PyMySQL
conn_settings = {
    'host': 'sql12.freesqldatabase.com',
    'user': 'sql12801582',
    'password': 'IvHCGAvMHy',
    'database': 'sql12801582',
    'port': 3306
}

@app.route('/users', methods=['GET'])
def get_users():
    try:
        # Connect to the database
        conn = pymysql.connect(**conn_settings)
        cursor = conn.cursor()

        # Execute SQL query
        cursor.execute("SELECT * FROM Users")

        # Fetch column names and results
        columns = [desc[0] for desc in cursor.description]
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]

        # Close connections
        cursor.close()
        conn.close()

        # Return as JSON
        return jsonify(results)

    except Exception as e:
        # Catch any database or connection errors
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    # Run locally (Render or Railway will use Gunicorn)
    app.run(host='0.0.0.0', port=5000, debug=True)


""" import mysql.connector
from mysql.connector import Error

def connect_db():
    try:
        connection = mysql.connector.connect(
            host='sql12.freesqldatabase.com',
            database='sql12801582',
            user='sql12801582',
            password='IvHCGAvMHy',
            port=3306
        )

        if connection.is_connected():
            print("✅ Successfully connected to FreeSQLDatabase.com")

            # Example: test query
            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE();")
            record = cursor.fetchone()
            print("Connected to database:", record)

            cursor.close()
            connection.close()
            print("MySQL connection is closed")

    except Error as e:
        print("❌ Error while connecting to MySQL:", e)

if __name__ == "__main__":
    connect_db() """
