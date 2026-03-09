from django.contrib import admin
from .models import Skill, Project


# Register your models here.
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'proficiency')
    search_fields = ('name', 'category')
    list_filter = ('category',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
        list_display = ('name', 'year','repository')
        search_fields = ('name','description', 'skills__name')
        list_filter = ('year','skills__category') 
