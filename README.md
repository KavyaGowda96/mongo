# Client Database Management System

A modern web-based client management system built with Flask and MongoDB.

## Features

- ✅ View all clients in a beautiful table
- ➕ Add new clients
- ✏️ Edit existing clients
- 🗑️ Delete clients
- 🔍 Search clients by name, ID, email, or city
- 📱 Responsive design for mobile and desktop

## Prerequisites

- Python 3.7+
- MongoDB installed and running on localhost:27017

## Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

2. Make sure MongoDB is running on your system
   - Windows: `net start MongoDB`
   - Linux/Mac: `sudo systemctl start mongod`

3. Test MongoDB connection:
```bash
python test_connection.py
```

4. (Optional) Load sample data:
```bash
python "from pymongo import MongoClient.py"
```

## MongoDB Connection Details

### Connection Configuration

The application connects to MongoDB with the following settings:
- **Host**: localhost
- **Port**: 27017
- **Database**: clientDB
- **Collection**: clients

### Connection Features

✅ **Automatic Connection Verification**: Tests connection on startup
✅ **Error Handling**: Graceful handling of connection failures
✅ **Health Check Endpoint**: `/api/health` to verify database status
✅ **Environment Variables**: Support for custom configuration
✅ **Timeout Protection**: 5-second timeout for connection attempts

### Custom Configuration

You can customize the MongoDB connection using environment variables:

```bash
# Set custom MongoDB URI
set MONGO_URI=mongodb://localhost:27017/

# Set custom database name
set DATABASE_NAME=myCustomDB

# Set custom collection name
set COLLECTION_NAME=myCustomCollection
```

Or create a `.env` file (copy from `.env.example`):
```bash
MONGO_URI=mongodb://localhost:27017/
DATABASE_NAME=clientDB
COLLECTION_NAME=clients
```

### Testing Connection

Run the connection test script:
```bash
python test_connection.py
```

This will verify:
- MongoDB is running and accessible
- Database and collection exist
- Display current data count
- Show sample records

## Running the Application

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

## API Endpoints

- `GET /api/health` - Check database connection status
- `GET /api/clients` - Get all clients
- `GET /api/clients/<client_id>` - Get a specific client
- `POST /api/clients` - Create a new client
- `PUT /api/clients/<client_id>` - Update a client
- `DELETE /api/clients/<client_id>` - Delete a client
- `GET /api/clients/search/<query>` - Search clients

## Usage

1. **View Clients**: All clients are displayed in the table on page load
2. **Add Client**: Click "Add New Client" button and fill in the form
3. **Edit Client**: Click the "Edit" button next to any client
4. **Delete Client**: Click the "Delete" button next to any client
5. **Search**: Type in the search box and click "Search" or press Enter

## Project Structure

```
Clientdb/
├── app.py                          # Flask backend application
├── config.py                       # MongoDB configuration
├── test_connection.py              # Connection test script
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── static/
│   ├── styles.css                 # CSS styles
│   └── script.js                  # JavaScript functionality
├── templates/
│   └── index.html                 # Main HTML page
└── client.json                    # Sample client data
```

## Technologies Used

- **Backend**: Flask (Python)
- **Database**: MongoDB
- **Frontend**: HTML5, CSS3, JavaScript
- **Design**: Modern gradient UI with responsive layout
