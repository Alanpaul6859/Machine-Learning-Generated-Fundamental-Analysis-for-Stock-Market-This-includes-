def generate_report(data, score):

report = {}

report["Revenue Growth"] = "Positive" if data["revenue_growth"].values[0] > 0 else "Negative"
report["Profitability"] = "High" if data["profit_margin"].values[0] > 0.2 else "Moderate"
report["Debt Level"] = "Low" if data["debt_to_equity"].values[0] < 1 else "High"

if score > 0.7:
    recommendation = "Strong Buy"
elif score > 0.4:
    recommendation = "Hold"
else:
    recommendation = "Sell"

report["ML Score"] = round(score,2)
report["Recommendation"] = recommendation

return report