from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from .models import News
from .forms import NewsForm

def news_list(request):
    items = News.objects.all()
    return render(request, 'news/list.html', {'items': items})

def news_detail(request, slug):
    news = get_object_or_404(News, slug=slug)
    return render(request, 'news/detail.html', {'news': news})

@login_required
@permission_required('news.add_news', raise_exception=True)
def news_create(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.author = request.user
            obj.save()
            return redirect('news_list')
    else:
        form = NewsForm()

    return render(request, 'news/form.html', {'form': form, 'mode': 'create'})

@login_required
@permission_required('news.change_news', raise_exception=True)
def news_update(request, slug):
    obj = get_object_or_404(News, slug=slug)

    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('news_detail', slug=obj.slug)
    else:
        form = NewsForm(instance=obj)

    return render(request, 'news/form.html', {'form': form, 'mode': 'edit', 'obj': obj})

@login_required
@permission_required('news.delete_news', raise_exception=True)
def news_delete(request, slug):
    obj = get_object_or_404(News, slug=slug)
    if request.method == 'POST':
        obj.delete()
        return redirect('news_list')
    return render(request, 'news/confirm_delete.html', {'obj': obj})
