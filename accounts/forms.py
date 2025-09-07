from django import forms
from django.contrib.auth.models import User
from .models import UserProfile,StudyPlan
from django.contrib.auth.forms import UserCreationForm




class SignupForm(forms.ModelForm):
    full_name = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
            UserProfile.objects.create(user=user, full_name=self.cleaned_data['full_name'])
        return user



class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)  # Make email required

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
        
        

from .models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['subject', 'message', 'rating']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }
