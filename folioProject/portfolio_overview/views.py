from django.shortcuts import render

# Create your views here.

def portfolio_overview(request):
    return render(request, "portfolio_overview.html")
