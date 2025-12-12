from django.shortcuts import render, redirect
from auth_review_app.models import Review
# from auth_review_app.form import CustomUserCreationForm
from django.contrib.auth import login
from django.contrib import messages

def home(request):
    reviews = Review.objects.all()

    context = {
        "review": reviews
    }
    return render (
            request,
            template_name='review/home.html',
            context=context
        )


# Create your views here.
