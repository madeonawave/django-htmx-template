from functools import wraps
from django.shortcuts import render

def partial_or_base(partial_template, base_template="base.html"):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            context = view_func(request, *args, **kwargs)
            if context is None:
                context = {}
            if not isinstance(context, dict):
                return context
            if request.is_partial:
                return render(request, partial_template, context)
            # Always pass all context (including sub_menu) to base template
            context = dict(context)
            context["content_template"] = partial_template
            return render(request, base_template, context)
        return _wrapped_view
    return decorator

