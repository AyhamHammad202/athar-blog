from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from blog import views

urlpatterns = [
    path("", views.index, name="home"),
    path("archive/", views.index, {"archive": True}, name="archive"),
    path("about/", TemplateView.as_view(template_name="blog/about.html"), name="about"),
    path("post/<str:slug>/", views.article, name="article"),
    path("admin/", admin.site.urls),
]
