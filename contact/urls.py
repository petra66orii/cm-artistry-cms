from django.urls import path
from .views import contact_form, get_csrf_token

urlpatterns = [
    path('', contact_form, name='contact-form'),
    path('get-csrf-token/', get_csrf_token, name='get-csrf-token'),
]