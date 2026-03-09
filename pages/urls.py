from django.urls import path
from pages import views

urlpatterns = [
    path('', views.about, name='home'),              # Homepage = About Me
    path('experience/', views.experience, name='experience'),  # Old home page renamed
    path('projects/', views.projects, name='projects'),
    path('contact/', views.contact, name='contact'),
]