# FILE: main/models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify



class Profile(models.Model):
    """
    Simple user profile attached to User.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.user.username} Profile"

class SkillCategory(models.Model):
    """
    Skill categories e.g., Graphic Design, Digital Marketing.
    """
    title = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    description = models.TextField()
    recommended_tools = models.TextField(blank=True, help_text="Comma-separated tools or short list.")
    resources_text = models.TextField(blank=True, help_text="Free learning resources or links.")
    image_name = models.CharField(max_length=200, default="placeholder.jpg")

    class Meta:
        ordering = ['title']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title




class Opportunity(models.Model):
    """
    Opportunities posted by admins (manual entry).
    """
    title = models.CharField(max_length=200)
    description = models.TextField()

    # Correct relationship
    category = models.ForeignKey(SkillCategory, on_delete=models.SET_NULL, null=True, blank=True)

    posted_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    apply_link = models.URLField(blank=True)

    # Extra info fields
    organization = models.CharField(max_length=200, blank=True, null=True)
    location = models.CharField(max_length=200, blank=True, null=True)
    difficulty = models.CharField(max_length=50, blank=True, null=True)
    time_required = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class SkillAssessment(models.Model):
    EXPERIENCE_CHOICES = [
        ("Beginner", "Beginner"),
        ("Intermediate", "Intermediate"),
        ("Advanced", "Advanced"),
    ]

    TIME_CHOICES = [
        ("Low", "1–3 hrs/week"),
        ("Medium", "4–7 hrs/week"),
        ("High", "8+ hrs/week"),
    ]

    GOAL_CHOICES = [
        ("Job Ready", "Get a Job"),
        ("Freelancing", "Freelancing"),
        ("Basic Skills", "Learn Basics"),
        ("Advanced Skills", "Advance in Career"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    goal = models.CharField(max_length=50, choices=GOAL_CHOICES)
    experience_level = models.CharField(max_length=50, choices=EXPERIENCE_CHOICES)
    time_commitment = models.CharField(max_length=50, choices=TIME_CHOICES)

    recommended_path = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} Assessment"



class ActivityLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.user} - {self.action}"


class ActivityLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.user} - {self.action}"




