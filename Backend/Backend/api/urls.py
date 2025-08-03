from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_page, name='login'),
    path('dashboard/', views.intern_page, name='intern_dashboard'),
    path('leaderboard/', views.leaderboard_page, name='leaderboard_page'),
    
    # API endpoints
    path('api/intern/', views.intern_details,name="api_intern_details"),
    path('api/leaderboard/', views.leaderboard,name= "api_leaderboard"),
]
