from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('register/', views.register, name='register'),
    path('accounts/login/', views.login, name='login'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('buy/', views.buybike, name='buy'),
    path('sell/', views.sellbike, name='sell'),
    path('bike/<int:pk>/', views.bike_detail, name='bike_detail'),
]