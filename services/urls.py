from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.login_user, name='login'),
    path('register/', views.register, name='register'),
    path('home/', views.home, name='home'),
    path('report/', views.report_issue, name='report'),
    path('track/', views.track_issue, name='track'),
    path('about/', views.about, name='about'),
    path('logout/', views.logout_user, name='logout'),
]