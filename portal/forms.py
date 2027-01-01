from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import VendorProfile, ForumPost, Booking

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=False)

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")

class VendorApplyForm(forms.ModelForm):
    class Meta:
        model = VendorProfile
        fields = ("business_name", "description", "phone")
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}

class ForumPostForm(forms.ModelForm):
    class Meta:
        model = ForumPost
        fields = ("title", "body")
        widgets = {"body": forms.Textarea(attrs={"rows": 5})}

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ("preferred_date", "message")
        widgets = {"preferred_date": forms.DateInput(attrs={"type": "date"})}
