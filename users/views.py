from .forms import CustomUserCreationForm
from django.views.generic import CreateView
from django.urls import reverse_lazy

class SignupView(CreateView):
    template_name = "users/signup.html"
    form_class = CustomUserCreationForm
    success_url = reverse_lazy("users:login")

