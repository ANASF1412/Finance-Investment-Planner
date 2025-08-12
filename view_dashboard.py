import mongoengine
mongoengine.connect('finance_planner_db')

from planner.models import UserProfile
from tabulate import tabulate
import colorama
from colorama import Fore, Back, Style

# Initialize colorama
colorama.init()

profiles = UserProfile.objects.order_by('-created_at')

# Create a table of profiles
table_data = []
for profile in profiles:
    # Get expected returns and risk level with defaults if not present
    expected_returns = getattr(profile, 'expected_returns', 0.0)
    risk_level = getattr(profile, 'risk_level', 'Medium')
    
    # Get projected growth with defaults if not present
    projected_growth = getattr(profile, 'projected_growth', {})
    ten_year_growth = projected_growth.get('10_years', 'N/A')
    
    table_data.append([
        str(profile.id),
        profile.name,
        profile.age,
        profile.field_of_work,
        ', '.join(profile.interests),
        profile.finance_background,
        profile.investment_plan,
        f"{expected_returns:.2f}%" if isinstance(expected_returns, (int, float)) else "N/A",
        risk_level,
        f"${ten_year_growth:,.2f}" if isinstance(ten_year_growth, (int, float)) else "N/A",
        profile.created_at.strftime('%Y-%m-%d %H:%M:%S')
    ])

headers = [
    "ID", "Name", "Age", "Field of Work", "Interests", "Finance Background", 
    "Investment Plan", "Expected Returns", "Risk Level", "10-Year Projection", "Created At"
]

print(f"\n{Fore.CYAN}{Style.BRIGHT}=== USER PROFILES DASHBOARD ==={Style.RESET_ALL}\n")
print(tabulate(table_data, headers=headers, tablefmt="fancy_grid"))
print(f"\n{Fore.GREEN}Total Profiles: {len(profiles)}{Style.RESET_ALL}")
print(f"\n{Fore.YELLOW}Note: Profiles will expire after 30 days (2,592,000 seconds) as configured in the TTL index.{Style.RESET_ALL}")

# Display detailed information for the most recent profile
if profiles:
    latest_profile = profiles.first()
    print(f"\n{Fore.CYAN}{Style.BRIGHT}=== LATEST PROFILE DETAILS ==={Style.RESET_ALL}")
    print(f"\n{Fore.WHITE}{Style.BRIGHT}Name:{Style.RESET_ALL} {latest_profile.name}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Age:{Style.RESET_ALL} {latest_profile.age}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Field of Work:{Style.RESET_ALL} {latest_profile.field_of_work}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Finance Background:{Style.RESET_ALL} {latest_profile.finance_background}")
    print(f"{Fore.WHITE}{Style.BRIGHT}Investment Plan:{Style.RESET_ALL} {latest_profile.investment_plan}")
    
    # Display expected returns and risk level
    expected_returns = getattr(latest_profile, 'expected_returns', 0.0)
    risk_level = getattr(latest_profile, 'risk_level', 'Medium')
    print(f"{Fore.GREEN}{Style.BRIGHT}Expected Annual Returns:{Style.RESET_ALL} {expected_returns:.2f}%")
    print(f"{Fore.YELLOW}{Style.BRIGHT}Risk Level:{Style.RESET_ALL} {risk_level}")
    
    # Display investment breakdown
    investment_breakdown = getattr(latest_profile, 'investment_breakdown', {})
    if investment_breakdown:
        print(f"\n{Fore.CYAN}{Style.BRIGHT}Investment Breakdown:{Style.RESET_ALL}")
        for category, percentage in investment_breakdown.items():
            print(f"  {Fore.WHITE}{Style.BRIGHT}{category}:{Style.RESET_ALL} {percentage}%")
    
    # Display projected growth
    projected_growth = getattr(latest_profile, 'projected_growth', {})
    if projected_growth:
        print(f"\n{Fore.MAGENTA}{Style.BRIGHT}Projected Growth (Starting with $100,000):{Style.RESET_ALL}")
        for period, amount in projected_growth.items():
            period_label = period.replace('_', ' ').title()
            print(f"  {Fore.WHITE}{Style.BRIGHT}{period_label}:{Style.RESET_ALL} ${amount:,.2f}")
    
    # Display recommendation
    recommendation = getattr(latest_profile, 'recommendation', 'No recommendation available')
    print(f"\n{Fore.BLUE}{Style.BRIGHT}Recommendation:{Style.RESET_ALL}")
    print(f"  {recommendation}")