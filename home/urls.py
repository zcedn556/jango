from django.contrib import admin
from django.urls import path

import home.views
app_name = "home"

urlpatterns = [
    path('', home.views.home, name='home')
]