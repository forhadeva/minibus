from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('locations/', views.locations, name='locations'),
    path('vehicle-details/', views.vehicle_details, name='vehicle_details'),
    path('services/', views.services, name='services'),
    path('policies/', views.policies, name='policies'),
    path('terms/', views.terms, name='terms'),
    path('confirmation/', views.confirmation, name='confirmation'),
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    path('submit-quote/', views.submit_quote, name='submit_quote'),
    path('submit-contact/', views.submit_contact, name='submit_contact'),
    path('add-vehicle/', views.add_vehicle, name='add_vehicle'),
    path('update-vehicle/<int:vehicle_id>/', views.update_vehicle, name='update_vehicle'),
    path('delete-vehicle/<int:vehicle_id>/', views.delete_vehicle, name='delete_vehicle'),
    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),
]
