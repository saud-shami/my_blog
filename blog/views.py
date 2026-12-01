from django.shortcuts import get_object_or_404, render, redirect
from .models import Post
from django.views.generic import ListView ,DetailView
from .forms import CommentForm

class PostList(ListView):
    model = Post
    queryset = Post.objects.filter(is_published=True)
    template_name = 'home.html'
    def get_queryset(self):
        posts = super().get_queryset()
        search_term = self.request.GET.get("q", "").strip()

        if search_term:
            posts = posts.filter(title__icontains=search_term)

        return posts    
    

class PostDetail(DetailView):
    model = Post
    queryset = Post.objects.filter(is_published=True)
    template_name = 'post_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # تمرير الفورم والتعليقات إلى الصفحة
        context['form'] = CommentForm()
        context['comments'] = self.object.comments.filter(is_approved=True) # عرض التعليقات الموافق عليها فقط
        return context

    # دالة إضافية لاستقبال التعليق عند إرساله عبر زر الإرسال (POST)
    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = self.object  # ربط التعليق بالمقال الحالي
            comment.save()
            return redirect(self.object.get_absolute_url())  # إعادة توجيه لنفس الصفحة ليظهر التعليق
        
        # لو فيه خطأ في الفورم، يعيد عرض الصفحة مع الأخطاء
        context = self.get_context_data(form=form)
        return self.render_to_response(context)

    
