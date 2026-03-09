from django.shortcuts import render
from pages.models import Skill
from pages.models import Project
from.forms import ContactForm
from django.core.mail import send_mail



# Create your views here.

def experience(request):
    skills = Skill.objects.all()
    return render(request, 'pages/experience.html', {
        'skills': skills
        })

def about(request):
    return render(request, 'pages/about.html')

def projects(request):
    projects = Project.objects.all().prefetch_related('skills')
    return render(request, 'pages/projects.html', {
        'projects': projects
        })

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            message_body = (
                f"Name: {name}\n"
                f"Email: {email}\n\n"
                f"Message:\n{message}"
            )

            try:
                send_mail(
                    'Email from Portfolio Contact Form',
                    message_body,
                    email,
                    ['dustinsisson.86@gmail.com']
                )
                return render(request, 'pages/contacts.html', {
                    'form': ContactForm(),
                    'success': True
                })

            except Exception as e:
                print(f"Error sending email: {e}")
                return render(request, 'pages/contacts.html', {
                    'form': form,
                    'error': "An error occurred while sending the email."
                })

    # GET request
    form = ContactForm()
    return render(request, 'pages/contacts.html', {'form': form})