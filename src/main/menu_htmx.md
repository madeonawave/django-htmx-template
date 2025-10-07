# Django + HTMX Menu with Direct URL Access

This tutorial explains how to set up a sidebar menu in Django using HTMX, so that:
- Clicking menu links loads content via HTMX (no full page reload).
- Directly accessing a URL (e.g. `/about/`) loads the correct content and layout.
- The menu and main content area work seamlessly for both HTMX and normal navigation.

## 1. Project Structure

    main/ 
        ├── middleware.py 
        ├── context_processors.py 
        ├── decorators.py
        ├── templates/ 
        │ ├── base.html 
        │ ├── menu.html 
        │ ├── about.html 
        │ ├── projects.html 
        │ └── ... 
        ├── views.py 
        ├── urls.py 
        └── ...


Assume your Django app is called `main`.


## 2. Middleware: Mark Partial (HTMX) Requests

Create `main/middleware.py`:

```python
from django.utils.deprecation import MiddlewareMixin

class PartialRequestMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # HTMX requests have the HX-Request header set to 'true'
        request._is_partial = request.headers.get("HX-Request") == "true"

        # Add a property to the request object for is_partial
        if not hasattr(request.__class__, "is_partial"):
            @property
            def is_partial(self):
                return getattr(self, "_is_partial", False)
            setattr(request.__class__, "is_partial", is_partial)
```

Add this middleware to your settings.py after Django's built-in middleware:

```python
        MIDDLEWARE = [
            ...
            'main.middleware.PartialRequestMiddleware',
            'django_htmx.middleware.HtmxMiddleware',
        ]
```

## 3. Context Processor: Expose is_partial to Templates
Create main/context_processors.py:
    
```python 
    def is_partial_default(request):
        # Always provide is_partial, defaulting to False if not present
        return {'is_partial': getattr(request, 'is_partial', False)}
```

Add to your TEMPLATES in settings.py:

```
    'OPTIONS': {
        'context_processors': [
            ...
            'main.context_processors.is_partial_default',
        ],
    },
```

## 4. The partial_or_base View Decorator

In main/decorators.py, use a decorator to render either a partial template (for HTMX) or the full base template (for direct access):

```python
    from functools import wraps
    from django.shortcuts import render
    
    def partial_or_base(partial_template, base_template="base.html"):
        def decorator(view_func):
            @wraps(view_func)
            def _wrapped_view(request, *args, **kwargs):
                context = view_func(request, *args, **kwargs) or {}
                if not isinstance(context, dict):
                    return context  # HttpResponse, etc.
                if getattr(request, "is_partial", False):
                    return render(request, partial_template, context)
                else:
                    context = dict(context)
                    context["content_template"] = partial_template
                    return render(request, base_template, context)
            return _wrapped_view
        return decorator
```

Use it on your views:

```python 
    from .decorators import partial_or_base

    @partial_or_base("about.html")
    def about(request):
        return {"page_title": "About Me"}
```

## 5. Templates
base.html

```html    
    <!DOCTYPE html>
    <html>
    <head>
        ...
        <script src="https://unpkg.com/htmx.org@2.0.6"></script>
    </head>
    <body>
        <!-- Topbar Navigation -->
        <nav class="navbar has-shadow is-fixed-top" role="navigation" aria-label="main navigation">
            <div class="container">
                <div class="navbar-brand">
                    <a class="navbar-item" href="/" fastClick>
                        <span class="htmx-logo">My Personal Blog</span>
                    </a>
                    <a role="button" class="navbar-burger" aria-label="menu" aria-expanded="false" data-target="navbarMenu"
                       onclick="document.getElementById('navbarMenu').classList.toggle('is-active'); this.classList.toggle('is-active');">
                        <span aria-hidden="true"></span>
                        <span aria-hidden="true"></span>
                        <span aria-hidden="true"></span>
                    </a>
                </div>
                {% include "navbar.html" %}
            </div>
        </nav>
        <div class="container">
            <div class="columns is-gapless">
                <div class="column main-content" id="main-content">
                    {% if content_template %}
                        {% include content_template %}
                    {% else %}
                        {% block content %}{% endblock %}
                    {% endif %}
                </div>
            </div>
            ...
        </div>
    </body>
    </html>
```

navbar.html

```html  
<div id="navbarMenu" class="navbar-menu">
    <div class="navbar-start">
        <a class="navbar-item" href="/about/" hx-get="/about/" hx-target="#main-content" hx-push-url="true">About</a>
        <a class="navbar-item" href="/projects/" hx-get="/projects/" hx-target="#main-content" hx-push-url="true">Side Projects</a>
        <a class="navbar-item" href="/python/" hx-get="/python/" hx-target="#main-content" hx-push-url="true">Python</a>
        <a class="navbar-item" href="/htmx/" hx-get="/htmx/" hx-target="#main-content" hx-push-url="true">HTMX</a>
        <a class="navbar-item" href="/writings/" hx-get="/writings/" hx-target="#main-content" hx-push-url="true">Writings</a>
    </div>
    <div class="navbar-end">

    </div>
</div>
```

### Content Templates
Each content page (e.g. about/about.html, projects/projects.html, etc.) contains the main section to be loaded into #main-content,
and the second-level menu. 

#### Subpages

For subpages (e.g. `/about/contact/`, `/projects/opensource/`), create templates in subfolders (e.g. `about/contact.html`, `projects/opensource.html`).  
The view will select the correct template based on the subpage parameter.

#### Example Directory Structure

    templates/
        about/
            about.html
            contact.html
            interests.html
        projects/
            projects.html
            opensource.html
            experiments.html
        python/
            python.html
            examples.html
            tips.html
        htmx/
            htmx.html
            hypermedia.html
            tips.html
        writings/
            writings.html
            essays.html
            notes.html

#### Example View

```python
def about(request, subpage=None):
    sub_menu = [
        {"url": "/about/", "label": "About Me"},
        {"url": "/about/contact/", "label": "Contact"},
        {"url": "/about/interests/", "label": "Interests"},
    ]
    subpage_templates = {
        "contact": "about/contact.html",
        "interests": "about/interests.html",
    }
    if subpage in subpage_templates:
        template = subpage_templates[subpage]
    else:
        template = "about/about.html"
    @partial_or_base(template)
    def inner(request, subpage=None):
        return {"sub_menu": sub_menu}
    return inner(request, subpage)

## 6. How It Works
 - HTMX navigation: Clicking a menu link sends an HTMX request. The middleware marks the request as partial, so the view returns only the content template.
 - Direct URL access: If you visit /about/ directly, the view returns the full base.html with the menu and the content included.
 - Context processor: Ensures is_partial is always available in templates if you want to use it for conditional rendering.


## 7. Summary Diagram

Here's a simple diagram of the request flow:


![HTMX Menu Flowchart](flowchart_menu_HTMX.png)

- HTMX requests (menu clicks) only update the main content area.
- Direct URL access renders the full page with menu and content.
- The context processor ensures is_partial is always available in templates.



