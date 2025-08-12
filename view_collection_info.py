import pymongo
import colorama
from colorama import Fore, Style
import json
import logging
import os

# Import MongoDB configuration to suppress heartbeat messages
import mongodb_config

# Initialize colorama
colorama.init()

# Disable MongoDB monitoring
os.environ['PYMONGO_MONITOR_ENABLED'] = 'false'

# Connect to MongoDB with monitoring disabled
client = pymongo.MongoClient("mongodb://localhost:27017/", 
                            serverSelectionTimeoutMS=5000,
                            connectTimeoutMS=5000,
                            socketTimeoutMS=5000,
                            heartbeatFrequencyMS=30000)
db = client["finance_planner_db"]
collection = db["user_profiles"]

# Get collection stats
stats = db.command("collStats", "user_profiles")

print(f"\n{Fore.CYAN}{Style.BRIGHT}=== COLLECTION INFORMATION ==={Style.RESET_ALL}\n")
print(f"{Fore.WHITE}{Style.BRIGHT}Collection Name:{Style.RESET_ALL} user_profiles")
print(f"{Fore.WHITE}{Style.BRIGHT}Database Name:{Style.RESET_ALL} finance_planner_db")
print(f"{Fore.WHITE}{Style.BRIGHT}Document Count:{Style.RESET_ALL} {stats['count']}")
print(f"{Fore.WHITE}{Style.BRIGHT}Size:{Style.RESET_ALL} {stats['size']} bytes")
print(f"{Fore.WHITE}{Style.BRIGHT}Average Document Size:{Style.RESET_ALL} {stats['avgObjSize'] if stats['count'] > 0 else 0} bytes")

# Get indexes
print(f"\n{Fore.CYAN}{Style.BRIGHT}=== INDEXES ==={Style.RESET_ALL}\n")
indexes = collection.index_information()
for index_name, index_info in indexes.items():
    print(f"{Fore.WHITE}{Style.BRIGHT}Index Name:{Style.RESET_ALL} {index_name}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Keys:{Style.RESET_ALL} {index_info['key']}")
    
    # Check if it's a TTL index
    if 'expireAfterSeconds' in index_info:
        ttl_seconds = index_info['expireAfterSeconds']
        ttl_days = ttl_seconds / 86400  # Convert seconds to days
        print(f"{Fore.GREEN}{Style.BRIGHT}TTL Index:{Style.RESET_ALL} Documents expire after {ttl_seconds} seconds ({ttl_days:.1f} days)")
    
    print()

# Get sample document
print(f"{Fore.CYAN}{Style.BRIGHT}=== SAMPLE DOCUMENT STRUCTURE ==={Style.RESET_ALL}\n")
sample = collection.find_one()
if sample:
    # Remove _id for cleaner output
    sample_id = sample.pop('_id', None)
    print(f"{Fore.WHITE}{Style.BRIGHT}_id:{Style.RESET_ALL} {sample_id}")
    
    for key, value in sample.items():
        if isinstance(value, dict):
            print(f"{Fore.WHITE}{Style.BRIGHT}{key}:{Style.RESET_ALL} {type(value).__name__}")
            for sub_key, sub_value in value.items():
                print(f"  {Fore.YELLOW}{sub_key}:{Style.RESET_ALL} {sub_value}")
        else:
            print(f"{Fore.WHITE}{Style.BRIGHT}{key}:{Style.RESET_ALL} {value}")
else:
    print(f"{Fore.RED}No documents found in the collection.{Style.RESET_ALL}")

# Close connection
client.close()