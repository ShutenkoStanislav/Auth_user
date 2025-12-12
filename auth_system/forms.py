from django.contrib.auth.forms import UserCreationForm
from auth_review_app.models import Review

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Review
        fields = UserCreationForm.Meta.fields = ('username', 'first_name', 'last_name')