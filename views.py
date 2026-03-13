from django.http import JsonResponse
from .financial_data import get_financial_data
from .ml_model import predict_score
from .report_generator import generate_report

def analyze_stock(request):

ticker = request.GET.get("ticker")

if not ticker:
    return JsonResponse({"error": "Ticker parameter required"})

data = get_financial_data(ticker)

score = predict_score(data.iloc[0])

report = generate_report(data, score)

return JsonResponse(report)