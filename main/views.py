from django.contrib.auth.decorators import login_required
from django.shortcuts import render


# Create your views here.
def home(request):
    return render(request, "index.html")


@login_required
def secret(request):
    return render(request, "secret.html")
