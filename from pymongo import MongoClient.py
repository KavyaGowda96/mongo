from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Create or select database
db = client["clientDB"]

# Create or select collection
clients = db["clients"]

# Sample client data
sample_clients = [
    {"name": "Kavya Gowda", "client_id": "C101", "email": "kavya@gmail.com", "phone": "9876543210", "city": "Bangalore", "status": "Active"},
    {"name": "Rahul Kumar", "client_id": "C102", "email": "rahul@gmail.com", "phone": "9123456780", "city": "Mysore", "status": "Active"},
    {"name": "Ananya Rao", "client_id": "C103", "email": "ananya@gmail.com", "phone": "9988776655", "city": "Mangalore", "status": "Inactive"}
]

# Insert documents
result = clients.insert_many(sample_clients)

print("Client Database Created!")
print("Inserted IDs:", result.inserted_ids)
