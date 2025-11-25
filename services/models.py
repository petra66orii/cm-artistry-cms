from django.db import models
from wagtail.models import Page
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from wagtail.api import APIField
from wagtail.images.api.fields import ImageRenditionField


# Create a "Services Index Page" to hold all your services
class ServicesIndexPage(Page):
    intro = RichTextField(blank=True)

    content_panels = Page.content_panels + [
        FieldPanel('intro')
    ]
    
    # This is the "parent" page for services
    subpage_types = ['services.ServicePage']
    max_count = 1 # You only need one of these index pages

# This is your new "Service" model
class ServicePage(Page):
    summary = models.TextField(
        help_text="A short summary of the service for the homepage highlight."
    )
    detailed_description = RichTextField(
        help_text="The full, detailed description of the service."
    )
    image = models.ForeignKey(
        'wagtailimages.Image',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        help_text="A high-quality image for this service."
    )

    # These are the fields that show up in the admin panel
    content_panels = Page.content_panels + [
        FieldPanel('summary'),
        FieldPanel('detailed_description'),
        FieldPanel('image'),
    ]

    api_fields = [
            APIField('summary'),
            APIField('detailed_description'),
            APIField('slug'),
            # This line was correct and should NOT crash
            ImageRenditionField('image_url', 'fill-800x600', source='image'),
            # This is the fix: use dunder notation
            APIField('image__title'),
        ]

    # This service page can't have any children
    subpage_types = []