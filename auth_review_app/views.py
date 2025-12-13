from django.shortcuts import render, redirect
from .models import Review
from .forms import ReviewForm
from django.contrib.auth.decorators import login_required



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

@login_required
def add_review(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.save()
            return redirect('home')
        else:
            form = ReviewForm()
        return render(
            request,
            template_name='review/add_review.html',
            context={'form': form}
        )

# Create your views here.
