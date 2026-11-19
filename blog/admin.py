#هو المسؤل عن التحكم فيما يظهر في لوحة الادارة(admin)
from django.contrib import admin
from .models import Post , Comment #كأننا نقول للادمن اذهب الى المودل اللي جنبك واحضر نموذج بوست لكي اراه واتعامل معه


class PostAdmin(admin.ModelAdmin):
    list_display =  ("title", "summary", "created_at")
    list_filter =("created_at",)
    search_fields =("title", "summary", "content")


    
class CommentAdmin(admin.ModelAdmin):
    list_display = ("name", "post", "created_at", "is_approved")
    list_filter = ("is_approved", "created_at")
    search_fields = ("name", "body", "post__title")
    list_editable = ("is_approved",)

# Register your models here.
admin.site.register(Post, PostAdmin) #خذ نموذج البوست الذي احضرناه واعرضه في لوحة التحكم الرئيسيه كقسم مستقل
admin.site.register( Comment, CommentAdmin)
