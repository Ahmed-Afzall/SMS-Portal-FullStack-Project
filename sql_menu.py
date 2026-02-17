import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="rj6pak79ddn4",
    database="student_mgmt_db"
)

cursor = conn.cursor()

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Update Student Status")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        email = input("Enter email: ")
        reg = input("Enter register number: ")

        query = """
        INSERT INTO core_student
        (name, email, register_number, course, batch, department, status, created_at)
        VALUES (%s, %s, %s, 'MDS', '2022-24', 'Stats', 'Active', NOW())
        """

        cursor.execute(query, (name, email, reg))
        conn.commit()
        print("Student Added!")

    elif choice == "2":
        cursor.execute("SELECT name, register_number FROM core_student")
        for row in cursor.fetchall():
            print(row)

    elif choice == "3":
        reg = input("Enter register number: ")
        cursor.execute(
            "UPDATE core_student SET status='Inactive' WHERE register_number=%s",
            (reg,)
        )
        conn.commit()
        print("Updated!")

    elif choice == "4":
        reg = input("Enter register number: ")
        cursor.execute(
            "DELETE FROM core_student WHERE register_number=%s",
            (reg,)
        )
        conn.commit()
        print("Deleted!")

    elif choice == "5":
        break

conn.close()
