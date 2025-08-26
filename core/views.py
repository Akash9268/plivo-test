from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import AppUser
from .forms import AppUserForm


def index(request):
    users = AppUser.objects.all()
    form = AppUserForm()
    return render(request, "core/user_list.html", {"users": users, "form": form})


def add_user(request):
    if request.method == "POST":
        form = AppUserForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect("index")


def delete_user(request, user_id: int):
    user = get_object_or_404(AppUser, id=user_id)
    if request.method == "POST":
        user.delete()
    return redirect("index")

# Create your views here.
