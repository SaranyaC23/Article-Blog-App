from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Q
from .models import Article, Standard

# ✅ Create a new category (Standard)
def create_category(request):
    if request.method == 'POST':
        category_data = request.POST['category']
        Standard.objects.create(category=category_data)
        return redirect('category_list')
    return render(request, 'create_category.html')

# ✅ List all categories
def category_list(request):
    data = Standard.objects.all()
    return render(request, 'category_list.html', {'data': data})

# ✅ Create a new article
def home(request):
    categories = Standard.objects.all()
    if request.method == 'POST':
        name = request.POST['name']
        desc = request.POST['desc']
        article_type_id = request.POST['article_type']
        image = request.FILES.get('image')
        video = request.FILES.get('video')

        article_type = get_object_or_404(Standard, id=article_type_id)

        Article.objects.create(
            name=name,
            desc=desc,
            article_type=article_type,
            image=image,
            video=video
        )
        return redirect('read')

    return render(request, 'home.html', {'categories': categories})

# ✅ Read all articles or search by name/desc
def read(request):
    search = request.GET.get('q')
    if search:
        data = Article.objects.filter(
            Q(name__icontains=search) | Q(desc__icontains=search),
            is_deleted=False
        ).order_by('-id')
    else:
        data = Article.objects.filter(is_deleted=False).order_by('-id')
    return render(request, 'read.html', {'data': data, 'search': search})

# ✅ Update an article
def update(request, sid):
    article = get_object_or_404(Article, id=sid)
    categories = Standard.objects.all()

    if request.method == 'POST':
        article.name = request.POST['name']
        article.desc = request.POST['desc']
        article_type_id = request.POST['article_type']
        article.article_type = get_object_or_404(Standard, id=article_type_id)

        if request.FILES.get('image'):
            article.image = request.FILES['image']
        if request.FILES.get('video'):
            article.video = request.FILES['video']

        article.save()
        return redirect('read')

    return render(request, 'update.html', {'data': article, 'categories': categories})

# ✅ Soft delete an article
def delete_data(request, sid):
    article = get_object_or_404(Article, id=sid)
    if request.method == 'POST':
        article.is_deleted = True
        article.deleted_at = timezone.now()
        article.save()
        return redirect('read')
    return render(request, 'delete.html', {'data': article})

# ✅ View deleted articles (history)
def article_history(request):
    data = Article.objects.filter(is_deleted=True).order_by('-deleted_at')
    return render(request, 'history.html', {'data': data})

# ✅ Restore a deleted article
def restore_article(request, sid):
    article = get_object_or_404(Article, id=sid, is_deleted=True)
    article.is_deleted = False
    article.deleted_at = None
    article.save()
    return redirect('article_history')
