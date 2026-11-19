from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["name", "body"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "اكتب اسمك", "class": "form-control"}),
            "body": forms.Textarea(attrs={"placeholder": "شاركنا رأيك...", "rows": 4, "class": "form-control"}),
        }
        labels = {"name": "الاسم", "body": "التعليق"}
