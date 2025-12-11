from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from bson import ObjectId
import os

app = Flask(__name__)

# MongoDB Configuration
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
DATABASE_NAME = os.getenv('DATABASE_NAME', 'clientDB')
COLLECTION_NAME = os.getenv('COLLECTION_NAME', 'clients')

# Connect to MongoDB with error handling
try:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    # Verify connection
    client.admin.command('ping')
    db = client[DATABASE_NAME]
    clients_collection = db[COLLECTION_NAME]
    print(f"✅ Successfully connected to MongoDB at {MONGO_URI}")
    print(f"📊 Database: {DATABASE_NAME}, Collection: {COLLECTION_NAME}")
except (ConnectionFailure, ServerSelectionTimeoutError) as e:
    print(f"❌ Failed to connect to MongoDB: {e}")
    print("⚠️  Make sure MongoDB is running on localhost:27017")
    client = None
    db = None
    clients_collection = None

# Home page route
@app.route('/')
def index():
    return render_template('index.html')

# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    if clients_collection is None:
        return jsonify({
            "status": "error",
            "message": "MongoDB connection not available"
        }), 503
    
    try:
        client.admin.command('ping')
        return jsonify({
            "status": "healthy",
            "database": DATABASE_NAME,
            "collection": COLLECTION_NAME,
            "mongodb": "connected"
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 503

# Get all clients
@app.route('/api/clients', methods=['GET'])
def get_clients():
    if clients_collection is None:
        return jsonify({"error": "Database connection not available"}), 503
    
    try:
        clients = list(clients_collection.find())
        for client in clients:
            client['_id'] = str(client['_id'])
        return jsonify(clients)
    except Exception as e:
        return jsonify({"error": f"Database error: {str(e)}"}), 500

# Get single client
@app.route('/api/clients/<client_id>', methods=['GET'])
def get_client(client_id):
    if clients_collection is None:
        return jsonify({"error": "Database connection not available"}), 503
    
    try:
        client = clients_collection.find_one({"client_id": client_id})
        if client:
            client['_id'] = str(client['_id'])
            return jsonify(client)
        return jsonify({"error": "Client not found"}), 404
    except Exception as e:
        return jsonify({"error": f"Database error: {str(e)}"}), 500

# Create new client
@app.route('/api/clients', methods=['POST'])
def create_client():
    if clients_collection is None:
        return jsonify({"error": "Database connection not available"}), 503
    
    try:
        data = request.json
        required_fields = ['name', 'client_id', 'email', 'phone', 'city', 'status']
        
        # Validate required fields
        if not all(field in data for field in required_fields):
            return jsonify({"error": "Missing required fields"}), 400
        
        # Check if client_id already exists
        if clients_collection.find_one({"client_id": data['client_id']}):
            return jsonify({"error": "Client ID already exists"}), 400
        
        result = clients_collection.insert_one(data)
        return jsonify({"message": "Client created successfully", "id": str(result.inserted_id)}), 201
    except Exception as e:
        return jsonify({"error": f"Database error: {str(e)}"}), 500

# Update client
@app.route('/api/clients/<client_id>', methods=['PUT'])
def update_client(client_id):
    if clients_collection is None:
        return jsonify({"error": "Database connection not available"}), 503
    
    try:
        data = request.json
        result = clients_collection.update_one(
            {"client_id": client_id},
            {"$set": data}
        )
        
        if result.matched_count > 0:
            return jsonify({"message": "Client updated successfully"})
        return jsonify({"error": "Client not found"}), 404
    except Exception as e:
        return jsonify({"error": f"Database error: {str(e)}"}), 500

# Delete client
@app.route('/api/clients/<client_id>', methods=['DELETE'])
def delete_client(client_id):
    if clients_collection is None:
        return jsonify({"error": "Database connection not available"}), 503
    
    try:
        result = clients_collection.delete_one({"client_id": client_id})
        
        if result.deleted_count > 0:
            return jsonify({"message": "Client deleted successfully"})
        return jsonify({"error": "Client not found"}), 404
    except Exception as e:
        return jsonify({"error": f"Database error: {str(e)}"}), 500

# Search clients
@app.route('/api/clients/search/<query>', methods=['GET'])
def search_clients(query):
    if clients_collection is None:
        return jsonify({"error": "Database connection not available"}), 503
    
    try:
        clients = list(clients_collection.find({
            "$or": [
                {"name": {"$regex": query, "$options": "i"}},
                {"client_id": {"$regex": query, "$options": "i"}},
                {"email": {"$regex": query, "$options": "i"}},
                {"city": {"$regex": query, "$options": "i"}}
            ]
        }))
        for client in clients:
            client['_id'] = str(client['_id'])
        return jsonify(clients)
    except Exception as e:
        return jsonify({"error": f"Database error: {str(e)}"}), 500

# Suppress socket.io 404 warnings from browser extensions
@app.route('/socket.io/')
def socket_io_fallback():
    return '', 204

if __name__ == '__main__':
    app.run(debug=True, port=5000)
