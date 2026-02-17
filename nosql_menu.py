from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["student_mgmt_nosql"]
collection = db["students"]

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

        collection.insert_one({
            "name": name,
            "email": email,
            "register_number": reg,
            "status": "Active"

            # another table addition such as achievement table - not whole just few columns-
        })

        print("Student Added!")

    elif choice == "2":
        print("\n--- Student Records ---\n")
        for student in collection.find():
            print(f"""
Name: {student.get('name')}
Email: {student.get('email')}
Register No: {student.get('register_number')}
Status: {student.get('status')}
---------------------------
            """)

    elif choice == "3":
        reg = input("Enter register number: ")

        collection.update_one(
            {"register_number": reg},
            {"$set": {"status": "Inactive"}}
        )

        print("Updated!")

    elif choice == "4":
        reg = input("Enter register number: ")

        collection.delete_one({"register_number": reg})

        print("Deleted!")

    elif choice == "5":
        break

client.close()

