from db import db
from bson.objectid import ObjectId  # for handling ObjectId

collection = db['students']

documents = collection.find()

for doc in documents:
    doc['_id'] = str(doc['_id'])  # convert ObjectId to string
    print(doc)
