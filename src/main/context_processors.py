
def is_partial_default(request):
    # Always provide is_partial, defaulting to False if not present
    return {'is_partial': getattr(request, 'is_partial', False)}

