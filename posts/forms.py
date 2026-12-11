from django import forms
from .models import Post, PostImage, Category


# ✅ Custom widget for multiple file uploads
class MultiFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class PostForm(forms.ModelForm):
    expire_at = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(
            attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            },
            format='%Y-%m-%dT%H:%M'  # HTML5 datetime-local format
        ),
        input_formats=['%Y-%m-%dT%H:%M']
    )
    images = forms.FileField(
        widget=MultiFileInput(
            attrs={
                'multiple': True,
                'class': 'form-control',
                'accept': 'image/*'
            }
        ),
        required=False,
        help_text='You can select multiple images (optional)'
    )

    class Meta:
        model = Post
        fields = ('title', 'description', 'category', 'post_type', 'location', 'price', 'images', 'expire_at')
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter post title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe your item or request in detail...'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'post_type': forms.Select(attrs={
                'class': 'form-select'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter location'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'placeholder': '0.00'
            }),
          
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].label = 'Title'
        self.fields['description'].label = 'Description'
        self.fields['category'].label = 'Category'
        self.fields['post_type'].label = 'Type'
        self.fields['location'].label = 'Location'
        self.fields['price'].label = 'Price (₹)'
        self.fields['price'].help_text = 'Leave blank if free / not applicable'
        self.fields['expire_at'].label = 'Expires At'
        self.fields['expire_at'].help_text = 'Optional: When should this post expire?'


class PostEditForm(PostForm):
    class Meta(PostForm.Meta):
        fields = ('title', 'description', 'category', 'post_type', 'status', 'location', 'price', 'images', 'expire_at')
        widgets = {
            **PostForm.Meta.widgets,
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['status'].label = 'Status'


class PostSearchForm(forms.Form):
    search = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search posts...'
        })
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label="All Categories",
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )
    post_type = forms.ChoiceField(
        choices=[('', 'All Types')] + Post.POST_TYPES,
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-select'
        })
    )
