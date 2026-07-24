def create_schema(cursor, conn):
    cursor.execute("DROP TABLE IF EXISTS dispatches")
    cursor.execute("""
        CREATE TABLE dispatches (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            service_type VARCHAR(50),
            status VARCHAR(50) DEFAULT 'pending'
        )
    """)
    conn.commit()
