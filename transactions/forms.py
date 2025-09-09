from django import forms
from .models import Transaction

class TransactionRequestForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ('message',)
        widgets = {
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Add a message to the owner...'
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['message'].label = 'Message to Owner'
        self.fields['message'].help_text = 'Optional: Add a personal message explaining why you want this item'
