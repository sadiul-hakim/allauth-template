from django import forms

from .models import UserProfile


class CustomSignupForm(forms.Form):
    first_name = forms.CharField(
        max_length=30, widget=forms.TextInput(attrs={"placeholder": "First Name"})
    )

    last_name = forms.CharField(
        max_length=30, widget=forms.TextInput(attrs={"placeholder": "Last Name"})
    )

    phone = forms.CharField(
        max_length=15, widget=forms.TextInput(attrs={"placeholder": "Phone"})
    )

    def signup(self, request, user):
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.save()

        profile = UserProfile(user=user)
        profile.phone = self.cleaned_data.get("phone", "")

        profile.save()
