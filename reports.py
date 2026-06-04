from collections import defaultdict

def monthly_summary(expenses):
    summary = defaultdict(float)
    for e in expenses:
        month = e.date[:7]  # YYYY-MM
        summary[month] += e.amount
    return summary

def category_breakdown(expenses):
    breakdown = defaultdict(float)
    for e in expenses:
        breakdown[e.category] += e.amount
    return breakdown
