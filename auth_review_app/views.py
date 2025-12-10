from django.shortcuts import render
from auth_review_app.models import Review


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
