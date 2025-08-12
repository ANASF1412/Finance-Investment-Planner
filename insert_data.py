from db import db  # import the db object from db.py

def insert_dummy_data():
    collection = db['students']
    result = collection.insert_one({"name": "Chief", "role": "Engineer", "status": "active"})
    print(f"Inserted document with ID: {result.inserted_id}")

if __name__ == "__main__":
    insert_dummy_data()
