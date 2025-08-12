from django.shortcuts import render, redirect, get_object_or_404
from .models import UserProfile
from django.http import HttpResponse
from datetime import datetime

def home(request):
    return render(request, 'planner/home.html')

def quiz_view(request):
    if request.method == 'POST':
        name = request.POST['name']
        age = int(request.POST['age'])
        field_of_work = request.POST['field']
        interests = request.POST.getlist('interests')
        finance_background = request.POST['finance']
        investment_plan = request.POST['plan']

        # Calculate recommendation and expected returns based on user profile
        recommendation, expected_returns, risk_level, investment_breakdown, projected_growth = calculate_investment_strategy(
            age, field_of_work, interests, finance_background, investment_plan
        )

        profile = UserProfile(
            name=name,
            age=age,
            field_of_work=field_of_work,
            interests=interests,
            finance_background=finance_background,
            investment_plan=investment_plan,
            recommendation=recommendation,
            expected_returns=expected_returns,
            risk_level=risk_level,
            investment_breakdown=investment_breakdown,
            projected_growth=projected_growth,
            created_at=datetime.now()
        )
        profile.save()

        return render(request, 'planner/result.html', {
            'recommendation': recommendation, 
            'profile': profile,
            'expected_returns': expected_returns,
            'risk_level': risk_level,
            'investment_breakdown': investment_breakdown,
            'projected_growth': projected_growth
        })

def calculate_investment_strategy(age, field_of_work, interests, finance_background, investment_plan):
    """Calculate investment strategy based on user profile"""
    # Default values
    expected_returns = 0.0
    risk_level = "Medium"
    investment_breakdown = {}
    projected_growth = {}
    
    # Basic recommendation logic
    if finance_background == 'beginner' and 'technology' in interests:
        recommendation = 'Start with mutual funds and SIPs in tech ETFs.'
        expected_returns = 8.5
        risk_level = "Medium"
        investment_breakdown = {
            'Tech ETFs': 40,
            'Index Funds': 30,
            'Mutual Funds': 20,
            'Cash/Savings': 10
        }
    elif finance_background == 'intermediate' and field_of_work == 'IT':
        recommendation = 'Consider stocks in AI/Cloud companies, plus crypto ETF.'
        expected_returns = 12.0
        risk_level = "High"
        investment_breakdown = {
            'Tech Stocks': 35,
            'Crypto ETF': 15,
            'Growth Funds': 30,
            'Index Funds': 15,
            'Cash/Savings': 5
        }
    elif investment_plan == 'long term':
        recommendation = 'Real estate, index funds, and PPFs.'
        expected_returns = 9.0
        risk_level = "Medium-Low"
        investment_breakdown = {
            'Real Estate': 40,
            'Index Funds': 30,
            'PPF/Fixed Income': 25,
            'Cash/Savings': 5
        }
    else:
        recommendation = 'Diversify across mutual funds, gold, and safe bonds.'
        expected_returns = 7.0
        risk_level = "Low"
        investment_breakdown = {
            'Mutual Funds': 35,
            'Gold': 15,
            'Bonds': 40,
            'Cash/Savings': 10
        }
    
    # Age-based adjustments
    if age < 30:
        expected_returns += 1.5
        risk_level = adjust_risk_level(risk_level, 1)  # Increase risk level
    elif age > 50:
        expected_returns -= 1.0
        risk_level = adjust_risk_level(risk_level, -1)  # Decrease risk level
    
    # Calculate projected growth over different time periods
    initial_investment = 100000  # Assuming 100,000 as base investment
    projected_growth = {
        '1_year': round(initial_investment * (1 + expected_returns/100), 2),
        '5_years': round(initial_investment * (1 + expected_returns/100)**5, 2),
        '10_years': round(initial_investment * (1 + expected_returns/100)**10, 2),
        '20_years': round(initial_investment * (1 + expected_returns/100)**20, 2)
    }
    
    return recommendation, expected_returns, risk_level, investment_breakdown, projected_growth

def adjust_risk_level(current_level, adjustment):
    """Adjust risk level up or down"""
    risk_levels = ["Low", "Medium-Low", "Medium", "Medium-High", "High"]
    
    try:
        current_index = risk_levels.index(current_level)
        new_index = max(0, min(len(risk_levels) - 1, current_index + adjustment))
        return risk_levels[new_index]
    except ValueError:
        # If current_level is not in the list, return Medium as default
        return "Medium"

def quiz_view(request):
    if request.method == 'POST':
        name = request.POST['name']
        age = int(request.POST['age'])
        field_of_work = request.POST['field']
        interests = request.POST.getlist('interests')
        finance_background = request.POST['finance']
        investment_plan = request.POST['plan']

        # Calculate recommendation and expected returns based on user profile
        recommendation, expected_returns, risk_level, investment_breakdown, projected_growth = calculate_investment_strategy(
            age, field_of_work, interests, finance_background, investment_plan
        )

        profile = UserProfile(
            name=name,
            age=age,
            field_of_work=field_of_work,
            interests=interests,
            finance_background=finance_background,
            investment_plan=investment_plan,
            recommendation=recommendation,
            expected_returns=expected_returns,
            risk_level=risk_level,
            investment_breakdown=investment_breakdown,
            projected_growth=projected_growth,
            created_at=datetime.now()
        )
        profile.save()

        return render(request, 'planner/result.html', {
            'recommendation': recommendation, 
            'profile': profile,
            'expected_returns': expected_returns,
            'risk_level': risk_level,
            'investment_breakdown': investment_breakdown,
            'projected_growth': projected_growth
        })
    
    return render(request, 'planner/quiz.html')

def dashboard(request):
    profiles = UserProfile.objects.order_by('-created_at')
    return render(request, 'planner/dashboard.html', {'profiles': profiles})

def profile_view(request):
    # Get the most recent profile for the user
    try:
        user_profile = UserProfile.objects.order_by('-created_at').first()
        return render(request, 'planner/profile.html', {'user_profile': user_profile})
    except:
        return render(request, 'planner/profile.html', {'user_profile': None})

def profile_detail(request, id):
    try:
        profile = UserProfile.objects.get(id=id)
        return render(request, 'planner/profile_detail.html', {'profile': profile})
    except UserProfile.DoesNotExist:
        from django.http import Http404
        raise Http404("User profile does not exist")

def edit_profile(request):
    try:
        user_profile = UserProfile.objects.order_by('-created_at').first()
        
        if request.method == 'POST':
            user_profile.name = request.POST['name']
            user_profile.age = int(request.POST['age'])
            user_profile.field_of_work = request.POST['field']
            user_profile.interests = request.POST.getlist('interests')
            user_profile.finance_background = request.POST['finance']
            user_profile.investment_plan = request.POST['plan']
            user_profile.save()
            
            return redirect('profile')
            
        return render(request, 'planner/edit_profile.html', {'user_profile': user_profile})
    except:
        return redirect('quiz')