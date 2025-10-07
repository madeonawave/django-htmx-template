from django.views.decorators.http import require_GET, require_http_methods, require_POST
from django.shortcuts import render
from .decorators import partial_or_base

@partial_or_base("index.html")
def index(request):
    return {}

# Example: add something to the request/context in a view
def about(request, subpage=None):
    request.extra_info = "This is extra info for About"
    sub_menu = [
        {"url": "/about/", "label": "About Me"},
        {"url": "/about/contact/", "label": "Contact"},
        {"url": "/about/interests/", "label": "Interests"},
    ]
    # Map subpage to template
    subpage_templates = {
        "contact": "about/contact.html",
        "interests": "about/interests.html",
    }
    if subpage in subpage_templates:
        template = subpage_templates[subpage]
    else:
        template = "about/about.html"
    # Use the partial_or_base decorator dynamically
    @partial_or_base(template)
    def inner(request, subpage=None):
        return {"page_title": "About Me", "extra_info": request.extra_info, "sub_menu": sub_menu}
    return inner(request, subpage)

def projects(request, subpage=None):
    projects_list = [
        {"name": "Project 1", "desc": "Short description 1"},
        {"name": "Project 2", "desc": "Short description 2"},
    ]
    sub_menu = [
        {"url": "/projects/", "label": "All Projects"},
        {"url": "/projects/opensource/", "label": "Open Source"},
        {"url": "/projects/experiments/", "label": "Experiments"},
    ]
    subpage_templates = {
        "opensource": "projects/opensource.html",
        "experiments": "projects/experiments.html",
    }
    if subpage in subpage_templates:
        template = subpage_templates[subpage]
    else:
        template = "projects/projects.html"
    @partial_or_base(template)
    def inner(request, subpage=None):
        return {"projects": projects_list, "sub_menu": sub_menu}
    return inner(request, subpage)

def python_code(request, subpage=None):
    sub_menu = [
        {"url": "/python/", "label": "Python Home"},
        {"url": "/python/examples/", "label": "Examples"},
        {"url": "/python/tips/", "label": "Tips & Tricks"},
    ]
    subpage_templates = {
        "examples": "python/examples.html",
        "tips": "python/tips.html",
    }
    if subpage in subpage_templates:
        template = subpage_templates[subpage]
    else:
        template = "python/python.html"
    @partial_or_base(template)
    def inner(request, subpage=None):
        return {"sub_menu": sub_menu}
    return inner(request, subpage)

def htmx_code(request, subpage=None):
    sub_menu = [
        {"url": "/htmx/", "label": "HTMX Intro"},
        {"url": "/htmx/hypermedia/", "label": "Hypermedia"},
        {"url": "/htmx/tips/", "label": "Tips & Tricks"},
    ]
    subpage_templates = {
        "hypermedia": "htmx/hypermedia.html",
        "tips": "htmx/tips.html",
    }
    if subpage in subpage_templates:
        template = subpage_templates[subpage]
    else:
        template = "htmx/htmx.html"
    @partial_or_base(template)
    def inner(request, subpage=None):
        return {"sub_menu": sub_menu}
    return inner(request, subpage)

def writings(request, subpage=None):
    sub_menu = [
        {"url": "/writings/", "label": "All Writings"},
        {"url": "/writings/essays/", "label": "Essays"},
        {"url": "/writings/notes/", "label": "Notes"},
    ]
    subpage_templates = {
        "essays": "writings/essays.html",
        "notes": "writings/notes.html",
    }
    if subpage in subpage_templates:
        template = subpage_templates[subpage]
    else:
        template = "writings/writings.html"
    @partial_or_base(template)
    def inner(request, subpage=None):
        return {"sub_menu": sub_menu}
    return inner(request, subpage)

