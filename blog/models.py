from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify


class Post(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "مسودة"
        PUBLIC = "published", "منشور"

    title = models.CharField("العنوان", max_length=200)
    slug = models.SlugField(max_length=220, unique=True, allow_unicode=True, editable=False)
    content = models.TextField("النص")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, editable=False)
    status = models.CharField("الحالة", max_length=10, choices=Status, default=Status.DRAFT)
    cover = models.CharField("الرسم", max_length=10, choices=[
        ("dawn", "شروق الجبال"), ("sea", "المنارة"), ("town", "المدينة"), ("woods", "الغابة")
    ], default="dawn")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField("تاريخ النشر", null=True, editable=False)

    class Meta:
        ordering = ["-published_at", "-pk"]
        verbose_name = "مقال"
        verbose_name_plural = "المقالات"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("article", args=[self.slug])

    @property
    def minutes(self):
        return (len(self.content.split()) + 199) // 200 or 1

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title, allow_unicode=True)[:200] or "post"
            self.slug = base
            i = 2
            while Post.objects.filter(slug=self.slug).exists():
                self.slug = f"{base}-{i}"
                i += 1
        if self.status == self.Status.DRAFT:
            self.published_at = None
        elif not self.published_at:
            self.published_at = timezone.now()
        super().save(*args, **kwargs)
