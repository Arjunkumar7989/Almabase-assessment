from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_contact, name='add_contact'),
    path('all/', views.get_contacts, name='get_contacts'),
    path('delete/<int:id>/', views.delete_contact, name='delete_contact'),
]
