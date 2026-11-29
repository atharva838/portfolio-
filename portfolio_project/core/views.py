from django.shortcuts import render

from projects.models import Project

from .models import EducationEntry, Skill


def home(request):
    featured_projects = Project.objects.all()[:3]
    skills = Skill.objects.all()
    context = {
        "featured_projects": featured_projects,
        "skills": skills,
        "active_tab": "home",
    }
    return render(request, "core/home.html", context)


def about(request):
    context = {
        "skills": Skill.objects.all(),
        "education": EducationEntry.objects.all(),
        "active_tab": "about",
    }
    return render(request, "core/about.html", context)


def connect(request):
    context = {"active_tab": "connect"}
    return render(request, "core/connect.html", context)
