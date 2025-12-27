"""Data models for Monarch Money integration."""

from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import Dict, Optional


class CategoryGroup(Enum):
    """Monarch Money category groups."""
    INCOME = "Income"
    FOOD_AND_DINING = "Food & Dining"
    SHOPPING = "Shopping"
    GIFTS_AND_DONATIONS = "Gifts & Donations"
    AUTO_AND_TRANSPORT = "Auto & Transport"
    HOUSING = "Housing"
    BILLS_AND_UTILITIES = "Bills & Utilities"
    TRAVEL_AND_LIFESTYLE = "Travel & Lifestyle"
    CHILDREN = "Children"
    EDUCATION = "Education"
    HEALTH_AND_WELLNESS = "Health & Wellness"
    FINANCIAL = "Financial"
    OTHER = "Other"
    BUSINESS = "Business"
    TRANSFERS = "Transfers"


class Category(Enum):
    """Monarch Money categories."""
    # Income
    PAYCHECKS = "Paychecks"
    INTEREST = "Interest"
    OTHER_INCOME = "Other Income"
    BUSINESS_INCOME = "Business Income"
    DIVIDENDS_CAPITAL_GAINS = "Dividends & Capital Gains"

    # Food & Dining
    GROCERIES = "Groceries"
    RESTAURANTS_BARS = "Restaurants"
    COFFEE_SHOPS = "Coffee Shops and Bars"
    FAST_FOOD = "Fast Food"

    # Shopping
    SHOPPING = "Shopping"
    CLOTHING = "Clothing"
    FURNITURE_HOUSEWARES = "Furniture & Housewares"
    ELECTRONICS = "Electronics and Software"

    # Gifts & Donations
    CHARITY = "Charity"
    GIFTS = "Gifts"

    # Auto & Transport
    AUTO_PAYMENT = "Auto Payment"
    PUBLIC_TRANSIT = "Public Transit"
    GAS = "Gas"
    AUTO_MAINTENANCE = "Auto Maintenance"
    PARKING_TOLLS = "Parking & Tolls"
    TAXI_RIDE_SHARES = "Taxi & Ride Shares"

    # Housing
    MORTGAGE = "Mortgage"
    RENT = "Rent"
    HOME_IMPROVEMENT = "Home Improvement"

    # Bills & Utilities
    GARBAGE = "Garbage"
    WATER = "Water"
    GAS_ELECTRIC = "Gas & Electric"
    INTERNET_CABLE = "Internet & Cable"
    PHONE = "Phone"

    # Travel & Lifestyle
    TRAVEL_VACATION = "Travel & Vacation"
    ENTERTAINMENT_RECREATION = "Entertainment & Recreation"
    PERSONAL = "Personal"
    PETS = "Pets"
    FUN_MONEY = "Fun Money"

    # Children
    CHILD_CARE = "Child Care"
    CHILD_ACTIVITIES = "Child Activities"

    # Education
    STUDENT_LOANS = "Student Loans"
    EDUCATION = "Education"

    # Health & Wellness
    PERSONAL_CARE = "Personal Care"
    MEDICAL = "Medical"
    DENTIST = "Dentist"

    # Financial
    LOAN_REPAYMENT = "Loan Repayment"
    FINANCIAL_LEGAL_SERVICES = "Financial & Legal Services"
    FINANCIAL_FEES = "Financial Fees"
    CASH_ATM = "Cash & ATM"
    INSURANCE = "Insurance"
    TAXES = "Taxes"

    # Other
    UNCATEGORIZED = "Uncategorized"
    CHECK = "Check"
    MISCELLANEOUS = "Miscellaneous"
    PAY_BACK = "Pay & Back"
    FINANCIALFEES = "FinancialFees"

    # Business
    OFFICE_SUPPLIES_EXPENSES = "Office Supplies & Expenses"
    POSTAGE_SHIPPING = "Postage & Shipping"
    BUSINESS_INSURANCE = "Business Insurance"
    OFFICE_RENT = "Office Rent"
    ADVERTISING_PROMOTION = "Advertising & Promotion"
    BUSINESS_AUTO_EXPENSES = "Business Auto Expenses"
    BUSINESS_UTILITIES_COMMUNICATION = "Business Utilities & Communication"
    BUSINESS_TRAVEL_MEALS = "Business Travel & Meals"
    EMPLOYEE_WAGES_CONTRACT_LABOR = "Employee Wages & Contract Labor"

    # Transfers
    CREDIT_CARD_PAYMENT = "Credit Card Payment"
    BALANCE_ADJUSTMENTS = "Balance Adjustments"
    TRANSFER = "Transfer"
    BUY = "Buy"
    SELL = "Sell"


@dataclass
class BalanceHistory:
    """Represents balance history for an account."""
    account_name: str
    balances_by_date: Dict[str, float]  # {"YYYY-MM-DD": balance}
    
    def add_balance(self, date: date, balance: float) -> None:
        """Add a balance for a specific date."""
        self.balances_by_date[date.isoformat()] = balance
    
    def get_date_range(self) -> tuple[str, str]:
        """Returns (earliest_date, latest_date) as ISO strings."""
        dates = sorted(self.balances_by_date.keys())
        return (dates[0], dates[-1]) if dates else ("", "")


@dataclass
class Transaction:
    """
    Represents a single financial transaction in Monarch Money format.
    
    Attributes:
        date: Transaction date in YYYY-MM-DD format
        merchant: Description/name of the merchant or transaction
        category: Optional category (empty string if uncategorized)
        account: Account name this transaction belongs to
        original_statement: Original description from financial institution
        notes: Optional notes or additional context
        amount: Transaction amount (positive for income, negative for expenses)
    """
    date: str  # YYYY-MM-DD
    merchant: str
    category: str
    account: str
    original_statement: str
    notes: str
    amount: float
    
    def __post_init__(self):
        """Validate the transaction data."""
        # Ensure date is in correct format
        if not self.date or len(self.date) != 10:
            raise ValueError(f"Invalid date format: {self.date}. Expected YYYY-MM-DD")
        
        # Ensure account is set
        if not self.account:
            raise ValueError("Account name is required")
    
    @property
    def is_income(self) -> bool:
        """Returns True if this is an income/deposit transaction."""
        return self.amount > 0
    
    @property
    def is_expense(self) -> bool:
        """Returns True if this is an expense/withdrawal transaction."""
        return self.amount < 0