from django.db import models
from django.urls import reverse

# Create your models here.
class Post(models.Model):
    title = models.CharField("عنوان التدوينة", max_length=220)
    slug = models.SlugField("الرابط المختصر", max_length=240, unique=True, blank=True)
    summary = models.TextField("وصف مختصر", max_length=350)
    content = models.TextField("محتوى التدوينة")
    image = models.ImageField("الصورة الرئيسية", upload_to="blog_images/", blank=True, null=True)
    created_at = models.DateTimeField("تاريخ النشر", auto_now_add=True)
    is_published = models.BooleanField("منشور", default=False)
                

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "تدوينة"
        verbose_name_plural = "التدوينات"


    def get_absolute_url(self):
        return reverse("post_detail", kwargs={"slug": self.slug})   

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments", verbose_name="المقال")
    name = models.CharField("الاسم", max_length=80)
    body = models.TextField("التعليق", max_length=1000)
    created_at = models.DateTimeField("تاريخ التعليق", auto_now_add=True)
    is_approved = models.BooleanField("موافق عليه", default=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "تعليق"
        verbose_name_plural = "التعليقات"

    def __str__(self):
        return f"{self.name} - {self.post.title}"


