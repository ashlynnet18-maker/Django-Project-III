from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("projects/", views.projects, name="projects"),
    path("projects/<slug:slug>/", views.detail, name="detail"),
    *(path(f"{page}/", views.profile_page, {"page": page}, name=page) for page in views.PAGES),
    path("admin/", admin.site.urls),
]
