from django.shortcuts import get_object_or_404, render
from . import profile
from .models import Project

PAGES = {"about": "About", "skills": "Skills", "resume": "Résumé", "contact": "Contact"}

def home(request):
    return render(request, "home.html", {"projects": Project.objects.exclude(slug="rush-the-river")[:3]})

def projects(request):
    return render(request, "projects.html", {"projects": Project.objects.all()})

def detail(request, slug):
    return render(request, "detail.html", {"project": get_object_or_404(Project, slug=slug)})

def profile_page(request, page):
    return render(request, "profile.html", {
        "page": page, "title": PAGES[page], "email": profile.CONTACT_EMAIL,
        "linkedin": profile.LINKEDIN_URL, "resume_path": profile.RESUME_PATH,
    })
