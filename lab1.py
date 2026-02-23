import psycopg2

nodes = [
    {"host": "localhost", "port": 5433, "dbname": "university_db"},
    {"host": "localhost", "port": 5434, "dbname": "university_db"}
]

for node in nodes:
    try:
        conn = psycopg2.connect(
            host=node["host"],
            port=node["port"],
            dbname=node["dbname"],
            user="postgres",
            password="password123"
        )
        cur = conn.cursor()
        cur.execute("SELECT * FROM students")
        rows = cur.fetchall()  # fetch all rows

        print(f"Node {node['port']}:")
        for row in rows:
            print(row)  # print each student record

        conn.close()
    except Exception as e:
        print(f"Error connecting to node {node['port']}: {e}")
