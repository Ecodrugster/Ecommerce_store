from django.urls import path
from django.contrib.auth import views as auth_view
from . import views

urlpatterns = [
    path('', views.ProductListView.as_view(), name='main'),
    path('catalog/', views.ProductListView.as_view(), name='catalog'),
    path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),
    path('statistics/', views.statistics, name='statistics'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('test/', views.TestTemplateView.as_view()),
    path('register/', views.register, name='register'),
    path('users/register/', views.register),
    path('login/', auth_view.LoginView.as_view(template_name='main/login.html'), name='login'),
    path('users/login/', auth_view.LoginView.as_view(template_name='main/login.html')),
    path('logout/', auth_view.LogoutView.as_view(), name='logout'),
    path('users/logout/', auth_view.LogoutView.as_view()),
    path('accounts/profile/', views.accounts_profile, name='accounts_profile'),
    
]
