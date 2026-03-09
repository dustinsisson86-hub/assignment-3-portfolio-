from django.db import models




# Create your models here.
class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=100, blank=True)
    proficiency = models.PositiveBigIntegerField(default=0)
    description = models.TextField()

    class Meta:
        ordering = ['name']
       


    def __str__(self):
        return self.name

class Project(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    repository = models.URLField(blank=True)
    year = models.PositiveIntegerField(blank=True, null=True)
    skills = models.ManyToManyField(Skill, related_name='projects', blank=True)
    image = models.ImageField(upload_to='project_images/', blank=True, null=True)

    class Meta:
        ordering = ['-year', 'name']

    def __str__(self):
        return self.name
