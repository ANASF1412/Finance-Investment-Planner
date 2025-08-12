import mongoengine
import json
from bson import ObjectId
from datetime import datetime
import colorama
from colorama import Fore, Style
import logging
import os

# Import MongoDB configuration to suppress heartbeat messages
import mongodb_config

# Initialize colorama
colorama.init()

# Custom JSON encoder to handle MongoDB ObjectId and datetime
class MongoJSONEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, ObjectId):
            return str(obj)
        if isinstance(obj, datetime):
            return obj.strftime('%Y-%m-%d %H:%M:%S')
        return json.JSONEncoder.default(self, obj)

# Connect to MongoDB with logging disabled
os.environ['PYMONGO_MONITOR_ENABLED'] = 'false'
mongoengine.connect('finance_planner_db', tz_aware=True)

# Import the UserProfile model
from planner.models import UserProfile

# Get all profiles
profiles = UserProfile.objects.order_by('-created_at')

print(f"\n{Fore.CYAN}{Style.BRIGHT}=== USER PROFILES DATA ({len(profiles)} profiles) ==={Style.RESET_ALL}\n")

# Display each profile as formatted JSON
for i, profile in enumerate(profiles, 1):
    print(f"{Fore.GREEN}{Style.BRIGHT}Profile #{i}: {profile.name}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{'-' * 50}{Style.RESET_ALL}")
    
    # Print basic information
    print(f"{Fore.WHITE}{Style.BRIGHT}ID:{Style.RESET_ALL} {profile.id}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Name:{Style.RESET_ALL} {profile.name}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Age:{Style.RESET_ALL} {profile.age}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Field of Work:{Style.RESET_ALL} {profile.field_of_work}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Interests:{Style.RESET_ALL} {', '.join(profile.interests)}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Finance Background:{Style.RESET_ALL} {profile.finance_background}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Investment Plan:{Style.RESET_ALL} {profile.investment_plan}")
    
    # Print investment details
    expected_returns = getattr(profile, 'expected_returns', None)
    if expected_returns is not None:
        print(f"{Fore.GREEN}{Style.BRIGHT}Expected Returns:{Style.RESET_ALL} {expected_returns:.2f}%")
    
    risk_level = getattr(profile, 'risk_level', None)
    if risk_level:
        print(f"{Fore.YELLOW}{Style.BRIGHT}Risk Level:{Style.RESET_ALL} {risk_level}")
    
    # Print investment breakdown
    investment_breakdown = getattr(profile, 'investment_breakdown', {})
    if investment_breakdown:
        print(f"\n{Fore.CYAN}{Style.BRIGHT}Investment Breakdown:{Style.RESET_ALL}")
        for category, percentage in investment_breakdown.items():
            print(f"  {Fore.WHITE}{Style.BRIGHT}{category}:{Style.RESET_ALL} {percentage}%")
    
    # Print projected growth
    projected_growth = getattr(profile, 'projected_growth', {})
    if projected_growth:
        print(f"\n{Fore.MAGENTA}{Style.BRIGHT}Projected Growth (Starting with $100,000):{Style.RESET_ALL}")
        for period, amount in projected_growth.items():
            period_label = period.replace('_', ' ').title()
            print(f"  {Fore.WHITE}{Style.BRIGHT}{period_label}:{Style.RESET_ALL} ${amount:,.2f}")
    
    print(f"{Fore.WHITE}{Style.BRIGHT}Created At:{Style.RESET_ALL} {profile.created_at}")
    print(f"\n{Fore.YELLOW}{'=' * 50}{Style.RESET_ALL}\n")

if not profiles:
    print(f"{Fore.RED}No profiles found in the database.{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Try taking the investment quiz to create a profile.{Style.RESET_ALL}")