from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Post


class BlogTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = get_user_model().objects.create_superuser(username="owner")

    def publish(self, title):
        return Post.objects.create(
            title=title, author=self.owner, content="<script>alert(1)</script>",
            status=Post.Status.PUBLIC,
        )

    def test_arabic_urls(self):
        post = self.publish("صباح الخير")
        self.assertEqual(post.slug, "صباح-الخير")
        self.assertEqual(self.publish(post.title).slug, "صباح-الخير-2")
        self.assertEqual(self.publish("🌱").slug, "post")
        response = self.client.get(post.get_absolute_url())
        self.assertContains(response, 'dir="rtl"')
        self.assertContains(response, "&lt;script&gt;")
        self.assertEqual(self.client.get("/post/missing/").status_code, 404)

    def test_pagination(self):
        posts = [self.publish(str(i)) for i in range(11)]
        response = self.client.get("/")
        self.assertEqual(response.context["featured"], posts[-1])
        self.assertEqual(response.context["entries"], posts[-2:0:-1])
        self.assertEqual(self.client.get("/?page=2").context["entries"], posts[:1])

    def test_public_access(self):
        self.assertRedirects(self.client.get("/admin/"), "/admin/login/?next=/admin/")
        self.assertEqual(self.client.get("/").status_code, 200)
        self.publish("حكاية")
        self.publish("صباح")
        found = self.client.get("/archive/", {"q": "حكاية"})
        self.assertContains(found, "حكاية")
        self.assertNotContains(found, "صباح")

    def test_admin_lifecycle(self):
        self.client.force_login(self.owner)
        data = dict(title="مساء", content="نص", status="draft", cover="sea", _save="1")
        self.client.post(reverse("admin:blog_post_add"), data)
        post = Post.objects.get()
        self.assertEqual(post.author, self.owner)
        self.assertIsNone(post.published_at)
        url = post.get_absolute_url()
        change = reverse("admin:blog_post_change", args=[post.pk])
        self.assertEqual(self.client.get(url).status_code, 404)
        self.client.post(change, {**data, "status": "published"})
        self.assertContains(self.client.get(url), "مساء")
        post.refresh_from_db()
        self.assertIsNotNone(post.published_at)
        self.client.post(change, {**data, "title": "مساء جديد"})
        self.client.logout()
        for path in ("/", "/archive/", "/archive/?q=مساء"):
            self.assertNotContains(self.client.get(path), "مساء جديد")
        self.assertEqual(self.client.get(url).status_code, 404)
        self.client.force_login(self.owner)
        self.client.post(reverse("admin:blog_post_delete", args=[post.pk]), {"post": "yes"})
        self.assertFalse(Post.objects.exists())
