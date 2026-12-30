from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from .models import Post


def published():
    return Post.objects.filter(status=Post.Status.PUBLIC)


def index(request, archive=False):
    posts = published()
    query = request.GET.get("q", "").strip()
    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))
    page = Paginator(posts, 10).get_page(request.GET.get("page"))
    entries = list(page)
    featured = entries.pop(0) if entries and not archive and page.number == 1 else None
    return render(request, "blog/index.html", {
        "page": page, "entries": entries, "featured": featured,
        "archive": archive, "query": query,
    })


def article(request, slug):
    return render(request, "blog/article.html", {"post": get_object_or_404(published(), slug=slug)})
