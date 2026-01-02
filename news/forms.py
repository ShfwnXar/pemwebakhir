from django import forms
from .models import News

class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title', 'content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Judul berita'}),
        }
    def clean_title(self):
        title = (self.cleaned_data.get('title') or '').strip()
        if len(title) < 5:
            raise forms.ValidationError("Judul minimal 5 karakter.")
        return title

    def clean_content(self):
        content = (self.cleaned_data.get('content') or '').strip()
        if len(content) < 20:
            raise forms.ValidationError("Isi berita minimal 20 karakter.")
        return content
