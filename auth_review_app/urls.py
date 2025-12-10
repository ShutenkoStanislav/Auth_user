from django.urls import path
from auth_review_app import views

urlpatterns = [
    path('', views.home, name="home")
]
