from django.contrib import admin
from .models import Profile, SkillAssessment, SkillCategory, Opportunity

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'location')

@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug')
    search_fields = ('title',)

@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'posted_by', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'description')

admin.site.register(SkillAssessment) 





