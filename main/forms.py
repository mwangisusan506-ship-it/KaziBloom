# FILE: main/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile, SkillAssessment, SkillCategory, Opportunity

class SignUpForm(UserCreationForm):
    """
    User signup with email.
    """
    email = forms.EmailField(max_length=254, required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('bio', 'location')

class SkillCategoryForm(forms.ModelForm):
    class Meta:
        model = SkillCategory
        fields = ('title', 'description', 'recommended_tools', 'resources_text')

class OpportunityForm(forms.ModelForm):
    class Meta:
        model = Opportunity
        fields = ('title', 'description', 'category', 'apply_link')


class AssessmentForm(forms.ModelForm):
    class Meta:
        model = SkillAssessment
        fields = ["goal", "experience_level", "time_commitment"]
