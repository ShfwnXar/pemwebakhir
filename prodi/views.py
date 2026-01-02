from django.shortcuts import render
from news.models import News

def landing(request):
    latest_news = News.objects.order_by('-created_at')[:3]
    return render(request, 'prodi/landing.html', {
        'latest_news': latest_news
    })

def about(request):
    return render(request, 'prodi/about.html')
