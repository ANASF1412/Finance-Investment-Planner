# Finance Planner Pro - User Guide

## Overview
Finance Planner Pro is a personalized investment planning application that provides tailored investment strategies based on your profile, including expected returns and projected growth over time.

## Key Features
- **Personalized Investment Recommendations**: Get customized investment advice based on your profile
- **Expected Returns Calculation**: See projected annual returns for your investment strategy
- **Risk Assessment**: Understand the risk level associated with your investment plan
- **Investment Breakdown**: View detailed allocation across different investment types
- **Long-term Projections**: See how your investments could grow over 1, 5, 10, and 20 years

## How to Use the Application

### 1. Start the Server
Run the application with our custom server script to filter out MongoDB heartbeat messages:
```
python run_server.py
```

### 2. Access the Application
Open your web browser and go to: http://127.0.0.1:8000/

### 3. Take the Investment Quiz
- Navigate to "Investment Quiz" in the top menu
- Fill out your personal information and investment preferences
- Submit the form to get your personalized investment strategy

### 4. View Your Results
After completing the quiz, you'll see a detailed results page showing:
- Your personalized investment recommendation
- Expected annual returns (percentage)
- Risk level assessment
- Investment breakdown across different asset classes
- Projected growth over different time periods

### 5. Dashboard
Visit the dashboard to see:
- Summary of all your investment profiles
- Latest expected returns
- 10-year projection for your investments
- History of all your investment recommendations

### 6. Profile Details
Click on "View Details" for any profile to see the complete investment strategy, including:
- Detailed investment breakdown
- Comprehensive growth projections
- Risk assessment
- Personalized recommendations

## Command-Line Tools

### View Dashboard in Terminal
To see a colorful dashboard in your terminal:
```
python view_dashboard.py
```

### View MongoDB Data
To check the raw data in MongoDB:
```
python view_data.py
```

### View Collection Information
To see MongoDB collection details and indexes:
```
python view_collection_info.py
```

## Notes
- All user profiles will automatically expire after 30 days
- Expected returns are calculated based on historical data and your risk profile
- Projections assume consistent returns over the specified time period
- The investment breakdown is tailored to your specific financial situation and goals