
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Contact

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email"]
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].help_text = ''
        self.fields['password1'].help_text = ''
        self.fields['password2'].help_text = ''
        self.fields['email'].help_text = ''

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user



class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = [
            'name',
            'email',
            'phone_number',
            'reason_to_contact',
            'how_did_you_find_us',
            'message',
        ]
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Name',
                'class': 'w-full px-3 py-2 border border-gray-300 rounded'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Email',
                'class': 'w-full px-3 py-2 border border-gray-300 rounded'
            }),
            'phone_number': forms.TextInput(attrs={
                'placeholder': 'Phone Number',
                'class': 'w-full px-3 py-2 border border-gray-300 rounded'
            }),
            'reason_to_contact': forms.Select(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded'
            }),
            'how_did_you_find_us': forms.Select(attrs={
                'class': 'w-full px-3 py-2 border border-gray-300 rounded'
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Message',
                'class': 'w-full px-3 py-2 border border-gray-300 rounded',
                'rows': 4
            }),
        }
