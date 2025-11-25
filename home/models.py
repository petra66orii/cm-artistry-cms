from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel
from wagtail.snippets.models import register_snippet


class HomePage(Page):
    body = RichTextField(blank=True)

    content_panels = Page.content_panels + [
        FieldPanel('body')
    ]


@register_snippet  # This decorator makes it editable in the admin
class Testimonial(models.Model):
    quote = models.TextField()
    author_name = models.CharField(max_length=100)
    company_or_title = models.CharField(
        max_length=100, 
        blank=True, 
        null=True, 
        help_text="e.g., 'Homeowner' or 'CEO of Cafe Name'"
    )
    is_approved = models.BooleanField(
        default=True, 
        help_text="Only approved testimonials will be shown on the site."
    )

    # These are the fields in the admin panel
    panels = [
        FieldPanel('quote'),
        FieldPanel('author_name'),
        FieldPanel('company_or_title'),
        FieldPanel('is_approved'),
    ]

    def __str__(self):
        return f'"{self.quote[:30]}..." by {self.author_name}'

    class Meta:
        ordering = ['-author_name']