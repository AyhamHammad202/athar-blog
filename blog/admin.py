from django.contrib import admin
from .models import Post

admin.site.site_header = "إدارة مدونة أثر"
admin.site.site_title = "أثر"


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "published_at")
    list_filter = ("status",)
    search_fields = ("title", "content")

    def save_model(self, request, obj, form, change):
        if not change:
            obj.author = request.user
        super().save_model(request, obj, form, change)
