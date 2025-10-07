from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("about/<str:subpage>/", views.about, name="about"),
    path("projects/", views.projects, name="projects"),
    path("projects/<str:subpage>/", views.projects, name="projects"),
    path("python/", views.python_code, name="python"),
    path("python/<str:subpage>/", views.python_code, name="python"),
    path("htmx/", views.htmx_code, name="htmx"),
    path("htmx/<str:subpage>/", views.htmx_code, name="htmx"),
    path("writings/", views.writings, name="writings"),
    path("writings/<str:subpage>/", views.writings, name="writings"),
]
