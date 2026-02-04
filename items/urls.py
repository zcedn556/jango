from django.contrib import admin
from django.urls import path

import items.views

app_name = "items"

urlpatterns = [
    path('list/', items.views.get_all, name="list"),
    path('create/', items.views.create, name="create_item"),
    path('delete/<int:pk>/', items.views.delete),
    path('<int:pk>/', items.views.get_details, name="detail"),
    path('edit/<int:pk>/', items.views.edit, name="edit")

]   