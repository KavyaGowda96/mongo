"""
MongoDB Connection Test Script
Run this to verify your MongoDB connection is working properly
"""

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
import sys

def test_mongodb_connection():
    """Test MongoDB connection and display database information"""
    
    print("=" * 60)
    print("MongoDB Connection Test")
    print("=" * 60)
    
    # Connection parameters
    mongo_uri = "mongodb://localhost:27017/"
    database_name = "clientDB"
    collection_name = "clients"
    
    try:
        print("\n🔄 Connecting to MongoDB...")
        print(f"   URI: {mongo_uri}")
        
        # Create client with timeout
        client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
        
        # Test connection
        client.admin.command('ping')
        print("✅ Successfully connected to MongoDB!\n")
        
        # Get database
        db = client[database_name]
        collection = db[collection_name]
        
        # Display database info
        print(f"📊 Database Information:")
        print(f"   Database: {database_name}")
        print(f"   Collection: {collection_name}")
        
        # Count documents
        doc_count = collection.count_documents({})
        print(f"   Total clients: {doc_count}\n")
        
        # List all databases
        print(f"📁 Available Databases:")
        for db_name in client.list_database_names():
            print(f"   - {db_name}")
        
        # Show sample data
        if doc_count > 0:
            print(f"\n📋 Sample Clients (first 3):")
            for idx, client_doc in enumerate(collection.find().limit(3), 1):
                print(f"\n   {idx}. Client ID: {client_doc.get('client_id', 'N/A')}")
                print(f"      Name: {client_doc.get('name', 'N/A')}")
                print(f"      Email: {client_doc.get('email', 'N/A')}")
                print(f"      City: {client_doc.get('city', 'N/A')}")
                print(f"      Status: {client_doc.get('status', 'N/A')}")
        else:
            print(f"\n⚠️  No clients found in database.")
            print(f"   Run 'python \"from pymongo import MongoClient.py\"' to load sample data")
        
        print("\n" + "=" * 60)
        print("✅ MongoDB Connection Test: PASSED")
        print("=" * 60)
        
        client.close()
        return True
        
    except ConnectionFailure:
        print("❌ Failed to connect to MongoDB!")
        print("\n⚠️  Error: Could not establish connection")
        print("\n💡 Solutions:")
        print("   1. Make sure MongoDB is installed")
        print("   2. Start MongoDB service:")
        print("      - Windows: net start MongoDB")
        print("      - Linux/Mac: sudo systemctl start mongod")
        print("   3. Check if MongoDB is running on port 27017")
        print("\n" + "=" * 60)
        return False
        
    except ServerSelectionTimeoutError:
        print("❌ MongoDB server selection timeout!")
        print("\n⚠️  Error: Server not responding")
        print("\n💡 Solutions:")
        print("   1. Verify MongoDB is running")
        print("   2. Check firewall settings")
        print("   3. Ensure MongoDB is listening on localhost:27017")
        print("\n" + "=" * 60)
        return False
        
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        print("\n" + "=" * 60)
        return False


if __name__ == "__main__":
    success = test_mongodb_connection()
    sys.exit(0 if success else 1)
