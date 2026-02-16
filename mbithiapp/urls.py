from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),        # Homepage
    path('contact/', views.contactus, name='contactus'),  # Contact page
]
