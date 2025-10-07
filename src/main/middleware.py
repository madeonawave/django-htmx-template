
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

