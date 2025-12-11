from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["testdb"]
users = db["users"]

def create_user():
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    city = input("Enter city: ")

    user_doc = {"name": name, "age": age, "city": city}
    result = users.insert_one(user_doc)
    print("User added with ID:", result.inserted_id)

def read_users():
    print("\n--- All Users ---")
    for user in users.find():
        print(user)

def read_user_by_name():
    name = input("Enter name to search: ")
    user = users.find_one({"name": name})
    print("Result:", user)

def update_user():
    name = input("Enter name to update: ")
    new_city = input("Enter new city: ")

    result = users.update_one({"name": name}, {"$set": {"city": new_city}})
    print("Matched:", result.matched_count, "Updated:", result.modified_count)

def delete_user():
    name = input("Enter name to delete: ")
    result = users.delete_one({"name": name})
    print("Deleted:", result.deleted_count)

# Menu-driven program
while True:
    print("\n----- MongoDB CRUD Menu -----")
    print("1. Create User")
    print("2. Read All Users")
    print("3. Read User By Name")
    print("4. Update User City")
    print("5. Delete User")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_user()
    elif choice == "2":
        read_users()
    elif choice == "3":
        read_user_by_name()
    elif choice == "4":
        update_user()
    elif choice == "5":
        delete_user()
    elif choice == "6":
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
