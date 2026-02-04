from django.shortcuts import render
from django.contrib.auth.views import LoginView
from items.models import Item


def home(request):
    items = Item.objects.all()
    return render(request, "home/index.html", {"items":items})



class Mylogin(LoginView):
    def form_valid(self, form):
        return super().form_valid(form)
    def get_success_url(self):
        return('/') 