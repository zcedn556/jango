from django.shortcuts import render, redirect, get_object_or_404
from items.models import Item
from items.forms import ItemForm
from django.urls import reverse



def get_all(request):
    items = Item.objects.all().prefetch_related('sizes')
    return render(request, "items/list.html", {"items": items})

def get_details(request,pk):
    item = get_object_or_404(Item, pk=pk)
    return render(request, "items/details.html", {"item": item})

def delete(request,pk):
    item = get_object_or_404(Item, pk=pk)
    item.delete()
    return redirect('/items/list')

def create(request):
    if request.method == "POST":
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("items:list")
    else:
        form = ItemForm()

    return render(request, "items/create.html", {"form": form})

def edit(request, pk):
    item = get_object_or_404(Item,pk=pk)

    if request.method == "POST":
        form = ItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            item = form.save()
            return redirect("items:detail", item.pk)
    else:
        form = ItemForm(instance=item)

    return render(request,"items/edit.html", { "form": form })

