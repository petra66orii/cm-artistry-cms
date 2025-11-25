from wagtail.api.v2.router import WagtailAPIRouter
# Import BaseAPIViewSet for snippets and PagesAPIViewSet for pages
from wagtail.api.v2.views import BaseAPIViewSet, PagesAPIViewSet 

# Import your models
from gallery.models import GalleryItemPage
from services.models import ServicePage
from home.models import Testimonial

# --- Create a new API viewset for your Testimonial snippet ---
class TestimonialsAPIViewSet(BaseAPIViewSet):
    model = Testimonial
    
    listing_default_fields = BaseAPIViewSet.listing_default_fields + [
        'quote', 
        'author_name', 
        'company_or_title'
    ]

# Create the router
api_router = WagtailAPIRouter('wagtailapi')

# Register your Page models (GalleryItemPage, ServicePage)
api_router.register_endpoint('pages', PagesAPIViewSet)

# Register your new Testimonials snippet endpoint
api_router.register_endpoint('testimonials', TestimonialsAPIViewSet)