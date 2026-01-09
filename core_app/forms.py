from .models import Post
from django import forms

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder':"Введите заголовок" , 'class':'my-form'}),
            'forms': forms.Textarea(attrs={'placeholder': "Введите конент",'rows' : 5 ,'class':'my-form'})
        }