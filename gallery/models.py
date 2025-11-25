from django.db import models
from wagtail.models import Page
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from wagtail.api import APIField
from wagtail.images.api.fields import ImageRenditionField

class GalleryIndexPage(Page):
    intro = RichTextField(blank=True)

    content_panels = Page.content_panels + [
        FieldPanel("intro"),
    ]

    subpage_types = ["gallery.GalleryItemPage"]
    max_count = 1


# This is your new "GalleryItem" model

class GalleryItemPage(Page):
    description = RichTextField(blank=True)
    image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    content_panels = Page.content_panels + [
        FieldPanel("image"),
        FieldPanel("description"),
    ]

    CATEGORY_CHOICES = [
        ("MURAL", "Mural"),
        ("POTTERY", "Pottery"),
        ("SIGN", "Sign Writing"),
    ]

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default="MURAL",
    )
    api_fields = [
        APIField("description"),
        APIField("category"),
        APIField("image_rendition", serializer=ImageRenditionField("fill-800x600", source="image")),
    ]
