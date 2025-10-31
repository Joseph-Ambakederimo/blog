from django import forms
from ckeditor.widgets import CKEditorWidget
from .models import *


choices = Category.objects.all().values_list('name', 'name')



class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'title_tag', 'category', 'text', 'image', 'video_url', 'tag')
        
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control ', 'placeholder': 'title'}),
            'title_tag': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'title tag'}),
            'category': forms.Select(choices=choices, attrs={'class': 'form-control'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'text'}),
            # 'image': forms.FileInput(attrs={'class': 'form-control'}),
            'video_url': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Video URL'}),
            'tag': forms.TextInput(attrs={'class': 'form-control', 'size': 'small'}),
        }



class EditForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'text', 'tag', #   'snippet'
)
        
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'title'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'text'}),
            'tag': forms.TextInput(attrs={'class': 'form-control', 'size': 'small'}),  # Adjust the size as needed

            # 'snippet': forms.Textarea(attrs={'class': 'form-control'}),

        }